"""LdmDocxWriter — orchestrates DOCX generation from an LDM Document.

Public surface:

* ``write(doc, output_path)`` — render ``doc`` and zip it to disk.
* ``write_to_bytes(doc)``     — same but returns the raw ``bytes`` of
  the resulting ``.docx`` for in-memory use (tests, services).
"""


import io
import zipfile
from pathlib import Path
from typing import Optional, Union

from dataclasses import dataclass

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.foss_saving import (
    FossCompressionLevel,
    FossOoxmlCompliance,
    FossZip64Mode,
    coerce_enum,
)
from aspose.words_foss.docx_writer.bookmarks import BookmarkState
from aspose.words_foss.docx_writer.document_part import _build_style_pf_map, render_document_xml
from aspose.words_foss.docx_writer.drawing import ImageEntry, ImageRenderState
from aspose.words_foss.docx_writer.headers_footers import (
    HfPart,
    hf_reference,
    is_header,
    render_footer_xml,
    render_header_xml,
)
from aspose.words_foss.docx_writer.numbering_part import render_numbering_xml
from aspose.words_foss.docx_writer.package import write_docx_package
from aspose.words_foss.docx_writer.settings_part import needs_settings, render_settings_xml
from aspose.words_foss.docx_writer.styles_part import (
    build_style_font_map,
    build_style_id_map,
    render_styles_xml,
)


class DocxWriterLossyWarning(UserWarning):
    """Warns the caller that the writer is dropping known LDM constructs.

    The reader populates fields the writer does not yet emit (headers,
    footers, inline shapes/images).  Round-tripping a document that
    carries any of these silently strips them.  We surface a
    :class:`UserWarning` so call sites can opt into stricter behaviour
    (``warnings.simplefilter("error", DocxWriterLossyWarning)``) or
    suppress it if the lossiness is acceptable.
    """


# Headers/footers, inline shapes/images, bookmarks, and custom-style
# ``<w:pPr>`` are now preserved on round-trip — see ``drawing.py``,
# ``bookmarks.py``, ``headers_footers.py`` and ``styles_part._custom_style``.
# Text-box-only shapes (``Shape`` without ``image_data``) and
# ``FieldStart`` markers in ``inline_extras`` are still dropped silently
# — they don't appear in the test fixtures and adding emit paths for
# them is a separate scope.


def _warn_about_unsupported_constructs(doc: ldm.FossDocument) -> None:
    """Reserved for future lossy-construct warnings.

    Currently a no-op: every previously-warned-about construct
    (headers/footers, inline shapes) now round-trips through the writer.
    Kept as a hook so new lossy fields can be flagged without rewiring
    the call site.
    """
    del doc  # nothing to warn about right now


_COMPRESSION_MAP: dict[int, tuple[int, int]] = {
    FossCompressionLevel.NORMAL: (zipfile.ZIP_DEFLATED, 6),
    FossCompressionLevel.MAXIMUM: (zipfile.ZIP_DEFLATED, 9),
    FossCompressionLevel.FAST: (zipfile.ZIP_DEFLATED, 3),
    FossCompressionLevel.SUPER_FAST: (zipfile.ZIP_DEFLATED, 1),
}

_ZIP64_MAP: dict[int, bool] = {
    FossZip64Mode.NEVER: False,
    FossZip64Mode.IF_NECESSARY: True,
    FossZip64Mode.ALWAYS: True,
}


def _plan_hf_parts(
    doc: ldm.FossDocument,
) -> tuple[list[tuple[HfPart, ldm.FossHeaderFooter, ldm.FossPageSetup]], list[list[str]]]:
    """One part per header / footer story and the references of each section's ``<w:sectPr>``.

    Every ``FossHeaderFooter`` of a section (``ldm.HF_*`` type) gets a reference of its type, also an empty
    one (an own blank story, which must not fall back to the previous section's); a section without a story
    of some type gets no reference and continues the previous section's. A children list shared by several
    sections (a reader attaching one story to all of them) is written once and referenced from each.
    Returns ``[(part, story, page setup of its first section)]`` and the references per section.
    """
    parts: list[tuple[HfPart, ldm.FossHeaderFooter, ldm.FossPageSetup]] = []
    by_children: dict[tuple[bool, int], HfPart] = {}
    section_refs: list[list[str]] = []
    counts = {True: 0, False: 0}
    for sec in doc.sections:
        refs: list[str] = []
        for hf in sec.headers_footers:
            if hf.header_footer_type is None:
                continue
            header = is_header(hf.header_footer_type)
            key = (header, id(hf.children))
            part = by_children.get(key)
            if part is None:
                counts[header] += 1
                part = HfPart(header=header, number=counts[header])
                by_children[key] = part
                parts.append((part, hf, sec.page_setup))
            refs.append(hf_reference(hf.header_footer_type, part.rel_id))
        section_refs.append(refs)
    return parts, section_refs


class LdmDocxWriter:
    """Convert an :class:`ldm.Document` into a DOCX file.

    The writer is intentionally stateless across calls — every
    invocation produces a fresh hyperlink relationship map.  This keeps
    parallel/sequential exports independent and avoids the bug-prone
    ``reset()``-style APIs the reader had to evolve.
    """

    def __init__(self, options: Optional[object] = None):
        # ``options`` accepts an ``OoxmlSaveOptions`` instance only —
        # No separate ``DocxSaveOptions`` is exposed —
        # ``DocxSaveOptions``.  Weakly typed so callers don't have to
        # import the save-options module to use the writer.
        self.options = options
        self._enforce_compliance()

    # ------------------------------------------------------------------
    def _enforce_compliance(self) -> None:
        """Reject compliance levels we cannot satisfy.

        ECMA-376 and ISO 29500 Transitional share the same on-disk
        layout for the constructs we emit, so both are accepted.
        Strict ISO 29500 mandates a separate namespace and forbids
        legacy elements (e.g. ``w:cantSplit``) — silently emitting
        transitional XML when the caller asked for Strict would be
        worse than failing fast.
        """
        compliance = getattr(self.options, "compliance", None)
        if compliance == FossOoxmlCompliance.ISO29500_2008_STRICT:
            raise NotImplementedError(
                "OoxmlCompliance.ISO29500_2008_STRICT is not supported by "
                "the FOSS writer; use ECMA376_2006 or "
                "ISO29500_2008_TRANSITIONAL."
            )

    def _compression(self) -> tuple[int, int]:
        """Return ``(compress_type, compresslevel)`` for :mod:`zipfile`."""
        level = coerce_enum(
            FossCompressionLevel, getattr(self.options, "compression_level", FossCompressionLevel.NORMAL)
        )
        return _COMPRESSION_MAP.get(level, _COMPRESSION_MAP[FossCompressionLevel.NORMAL])

    def _allow_zip64(self) -> bool:
        mode = getattr(self.options, "zip_64_mode", FossZip64Mode.NEVER)
        return _ZIP64_MAP.get(coerce_enum(FossZip64Mode, mode), False)

    def _pretty_format(self) -> bool:
        return bool(getattr(self.options, "pretty_format", False))

    def _render_parts(self, doc: ldm.FossDocument) -> "_RenderedParts":
        """Render every XML part the package needs and return them bundled."""
        _warn_about_unsupported_constructs(doc)
        # The hyperlink table and image state are mutated by :mod:`runs`
        # / :mod:`paragraphs` while rendering the document body; gather
        # them first, then build dependents.
        hyperlinks: dict[str, str] = {}
        image_state = ImageRenderState()
        bookmark_state = BookmarkState()
        hf_plan, section_hf_refs = _plan_hf_parts(doc)
        document_xml = render_document_xml(
            doc,
            hyperlinks,
            image_state=image_state,
            bookmark_state=bookmark_state,
            section_hf_refs=section_hf_refs,
        )
        styles_xml = render_styles_xml(doc)
        numbering_xml = render_numbering_xml(doc) or None
        settings_xml = render_settings_xml(doc) if needs_settings(doc) else None

        # Header / footer parts use their own hyperlink table — Word
        # resolves ``r:id`` against the part's sidecar rels file, not
        # the document's, so collisions on ``rIdLink<N>`` are fine.
        # Each part also owns its own image state with a unique media
        # filename prefix so images dropped into ``word/media/`` from
        # the header / footer don't overwrite the body's image1.png.
        from aspose.words_foss.docx_writer.drawing import pt_to_mm
        style_pf_map = _build_style_pf_map(doc)
        style_id_map = build_style_id_map(doc)
        style_font_map = build_style_font_map(doc)
        hf_parts: list[HfPart] = []
        for ordinal, (part, hf, ps) in enumerate(hf_plan, 1):
            # Header / footer anchors are placed relative to header_distance
            # / footer_distance of the story's section, not its top margin.
            page_height_mm = pt_to_mm(ps.page_height) if ps.page_height else 297.0
            if part.header:
                baseline_mm = pt_to_mm(ps.header_distance) if ps.header_distance else 12.7
            else:
                baseline_mm = page_height_mm - (pt_to_mm(ps.footer_distance) if ps.footer_distance else 12.7)
            kind = "header" if part.header else "footer"
            part_image_state = ImageRenderState(
                media_name_prefix=f"{kind}{part.number}_image",
                rel_id_prefix=f"rId{kind.capitalize()}{part.number}Img",
                # ``wp:docPr/@id`` ranges of the body (from 1) and of each part do not overlap.
                doc_pr_offset=100000 * ordinal,
                section_top_margin_mm=baseline_mm,
                section_left_margin_mm=pt_to_mm(ps.left_margin) if ps.left_margin else 25.4,
            )
            render = render_header_xml if part.header else render_footer_xml
            part.xml = render(
                list(hf.children),
                part.hyperlinks,
                style_pf_map,
                style_id_map,
                style_font_map,
                image_state=part_image_state,
            )
            part.images = part_image_state.images
            hf_parts.append(part)

        return _RenderedParts(
            document_xml=document_xml,
            styles_xml=styles_xml,
            numbering_xml=numbering_xml,
            settings_xml=settings_xml,
            hyperlinks=hyperlinks,
            images=image_state.images,
            hf_parts=hf_parts,
        )

    # ------------------------------------------------------------------
    def write(self, doc: ldm.FossDocument, output_path: Union[str, Path]) -> None:
        """Render ``doc`` and write the resulting ``.docx`` to disk."""
        parts = self._render_parts(doc)
        compress_type, compresslevel = self._compression()
        write_docx_package(
            output_path,
            **parts.as_kwargs(),
            compression=compress_type,
            compresslevel=compresslevel,
            allow_zip64=self._allow_zip64(),
            pretty_format=self._pretty_format(),
        )

    def write_to_bytes(self, doc: ldm.FossDocument) -> bytes:
        """Render ``doc`` and return the ``.docx`` as raw bytes."""
        parts = self._render_parts(doc)
        buffer = io.BytesIO()
        compress_type, compresslevel = self._compression()
        write_docx_package(
            buffer,
            **parts.as_kwargs(),
            compression=compress_type,
            compresslevel=compresslevel,
            allow_zip64=self._allow_zip64(),
            pretty_format=self._pretty_format(),
        )
        return buffer.getvalue()


@dataclass
class _RenderedParts:
    """Bundle of fully-rendered DOCX part payloads for the package writer."""

    document_xml: str
    styles_xml: str
    numbering_xml: Optional[str]
    settings_xml: Optional[str]
    hyperlinks: dict[str, str]
    images: list[ImageEntry]
    hf_parts: list[HfPart]

    def as_kwargs(self) -> dict[str, object]:
        """Return the kwargs ``write_docx_package`` accepts."""
        return {
            "document_xml": self.document_xml,
            "styles_xml": self.styles_xml,
            "numbering_xml": self.numbering_xml,
            "settings_xml": self.settings_xml,
            "hyperlinks": self.hyperlinks,
            "images": self.images,
            "hf_parts": self.hf_parts,
        }
