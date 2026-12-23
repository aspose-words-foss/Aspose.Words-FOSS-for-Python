"""Header / footer XML rendering.

Every ``FossHeaderFooter`` of every section becomes its own
``word/headerN.xml`` / ``word/footerN.xml`` part, referenced from that
section's ``<w:sectPr>`` with the story type (``default`` / ``first`` /
``even``, see ``ldm.HF_*``).  A section without a story of some type
gets no reference for it and so continues the previous section's one
(Word's "Link to Previous"), as in the source document.

Headers/footers in the test fixtures carry no inline shapes, bookmarks
or hyperlinks, so this first pass renders only ``<w:p>`` content.  When
that limitation matters, ``ImageRenderState`` / ``BookmarkState`` /
``rels`` would need to be threaded in alongside their own ``.rels``
sidecar — see ``package.py`` for the structure that's already in place
for the document part.
"""


from dataclasses import dataclass, field
from typing import Mapping

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.docx_writer.bookmarks import BookmarkState
from aspose.words_foss.docx_writer.constants import MC_URI, O_URI, R_URI, V_URI, W_URI
from aspose.words_foss.docx_writer.drawing import A_URI, PIC_URI, WP_URI, WPS_URI, ImageRenderState
from aspose.words_foss.docx_writer.paragraphs import render_paragraph
from aspose.words_foss.docx_writer.tables import render_table
from aspose.words_foss.docx_writer.xml_utils import XML_DECL, el


def _render_part(
    children: list[ldm.FossParagraph | ldm.FossTable],
    rels: dict,
    *,
    root_tag: str,
    style_pf_map: Mapping[str, ldm.FossParagraphFormat],
    style_id_map: Mapping[str, str],
    style_font_map: Mapping[str, ldm.FossFont],
    image_state: "ImageRenderState | None" = None,
) -> str:
    """Render a single ``<w:hdr>`` or ``<w:ftr>`` XML payload.

    ``children`` is an ordered list of paragraphs and tables preserving
    the original document order.  Empty lists still emit the root element
    with a single empty ``<w:p/>`` — Word rejects header / footer parts
    that contain no paragraphs.

    ``image_state`` accumulates images referenced from inside the part;
    the caller passes a fresh instance per part so the resulting
    ``ImageEntry`` rows can be wired into the part's sidecar ``.rels``
    file and added to ``word/media/`` with non-colliding filenames.
    """
    rendered: list[str] = []
    if image_state is None:
        image_state = ImageRenderState()
    bookmark_state = BookmarkState()
    for child in children:
        if isinstance(child, ldm.FossParagraph):
            rendered.append(
                render_paragraph(
                    child,
                    rels,
                    num_id_map={},
                    image_state=image_state,
                    bookmark_state=bookmark_state,
                    style_pf_map=style_pf_map,
                    style_id_map=style_id_map,
                    style_font_map=style_font_map,
                )
            )
        elif isinstance(child, ldm.FossTable):
            rendered.append(
                render_table(
                    child,
                    rels,
                    num_id_map={},
                    image_state=image_state,
                    bookmark_state=bookmark_state,
                    style_pf_map=style_pf_map,
                    style_id_map=style_id_map,
                    style_font_map=style_font_map,
                )
            )
    for _, bm_id in bookmark_state.drain_open():
        rendered.append(el("w:bookmarkEnd", {"w:id": bm_id}))
    if not rendered:
        rendered.append(el("w:p"))
    root = el(
        root_tag,
        {
            "xmlns:w": W_URI,
            "xmlns:r": R_URI,
            "xmlns:wp": WP_URI,
            "xmlns:a": A_URI,
            "xmlns:pic": PIC_URI,
            "xmlns:wps": WPS_URI,
            "xmlns:mc": MC_URI,
            "xmlns:v": V_URI,
            "xmlns:o": O_URI,
            # ``mc:Ignorable`` only lists prefixes whose namespace is
            # declared above; Word rejects the package otherwise.
            "mc:Ignorable": "wps",
        },
        rendered,
    )
    return XML_DECL + root


def render_header_xml(
    children: list[ldm.FossParagraph | ldm.FossTable],
    rels: dict,
    style_pf_map: Mapping[str, ldm.FossParagraphFormat],
    style_id_map: Mapping[str, str],
    style_font_map: Mapping[str, ldm.FossFont],
    image_state: "ImageRenderState | None" = None,
) -> str:
    return _render_part(
        children,
        rels,
        root_tag="w:hdr",
        style_pf_map=style_pf_map,
        style_id_map=style_id_map,
        style_font_map=style_font_map,
        image_state=image_state,
    )


def render_footer_xml(
    children: list[ldm.FossParagraph | ldm.FossTable],
    rels: dict,
    style_pf_map: Mapping[str, ldm.FossParagraphFormat],
    style_id_map: Mapping[str, str],
    style_font_map: Mapping[str, ldm.FossFont],
    image_state: "ImageRenderState | None" = None,
) -> str:
    return _render_part(
        children,
        rels,
        root_tag="w:ftr",
        style_pf_map=style_pf_map,
        style_id_map=style_id_map,
        style_font_map=style_font_map,
        image_state=image_state,
    )


# ``w:headerReference`` / ``w:footerReference`` ``w:type`` by ``ldm.HF_*`` value // 2.
_REFERENCE_TYPE = ("default", "first", "even")


def is_header(hf_type: int) -> bool:
    """``ldm.HF_*`` value of a header (even) rather than a footer (odd)."""
    return hf_type % 2 == 0


def hf_reference(hf_type: int, rid: str) -> str:
    """``<w:headerReference>`` / ``<w:footerReference>`` of story *hf_type* (``ldm.HF_*``) for ``<w:sectPr>``."""
    tag = "w:headerReference" if is_header(hf_type) else "w:footerReference"
    return el(tag, {"w:type": _REFERENCE_TYPE[hf_type // 2], "r:id": rid})


@dataclass
class HfPart:
    """One rendered header or footer part, the *number*-th of its kind (``header1.xml``, ...)."""

    header: bool
    number: int
    xml: str = ""
    hyperlinks: dict = field(default_factory=dict)
    images: list = field(default_factory=list)

    @property
    def target(self) -> str:
        """File name relative to ``word/`` (the ``Target`` in ``document.xml.rels``)."""
        return f"{'header' if self.header else 'footer'}{self.number}.xml"

    @property
    def path(self) -> str:
        return f"word/{self.target}"

    @property
    def rel_id(self) -> str:
        return f"rId{'Header' if self.header else 'Footer'}{self.number}"
