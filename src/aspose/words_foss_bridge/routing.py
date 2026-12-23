"""What the port's Document does for the formats it lacks: called by ``Document.__init__`` / ``save``.

``Document.__init__`` asks :func:`open_via_gateway` first, ``Document.save`` asks :func:`save_via_bridge` first; when
they return None the port's own code (kept as ``Document._init_port`` / ``Document._save_port``) runs unchanged.
There is nothing to install and nothing to switch off: every caller - user code, the bridge, the port's own code
and its tests - gets the same Document:

    import aspose.words_foss as aw

    doc = aw.Document("x.doc")          # binary DOC/DOT (by content, also as .rtf) -> DOCX gateway -> port Document
    doc.save("x.pdf")                   # PDF      -> bridge -> LDM -> FOSS pdf_writer
    doc.save("x.md")                    # Markdown -> bridge -> LDM -> FOSS md_writer
    doc.save("x.docx"); doc.save("x.txt")   # port writers, unchanged

Loading: Document(file_name | stream [, load_options [, increase_credit]]). If load_options.load_format names
DOC/DOT, or no format is given and the port's detector finds one, the source goes through the gateway; everything
else is the port's own reader. Load options other than the format (password, ...) are not applied on the gateway
path. Text RTF is read by neither the port nor FOSS (the FOSS "RTF reader" opens only binary DOC named .rtf).

Saving to PDF or Markdown - by SaveFormat.PDF / SaveFormat.MARKDOWN, by the file extension (.pdf, .md, .markdown),
by saving.MarkdownSaveOptions (mapped field by field to FOSS options), by saving.PdfSaveOptions (FOSS) or by
FossMarkdownSaveOptions - goes through the bridge. Streams are supported (written via a temporary file).
Returns SaveOutputParameters like the port does.

Arguments arrive as the port passes them: positional, ``...`` for "not given" (the wrapper's keyword patches have
already mapped keywords to positions).
"""
from __future__ import annotations

import io
import os
import tempfile
from pathlib import Path

import aspose.words_foss as aw  # noqa: E402  (port)
from aspose.words_foss.model.saving.saveoutputparameters import SaveOutputParameters  # noqa: E402
from aspose.words_foss.foss_saving import FossMarkdownSaveOptions, PdfSaveOptions as FossPdfSaveOptions  # noqa: E402
from . import gateway  # noqa: E402  (api: imported by save_via_bridge, the PDF/Markdown writers only when used)
from .ldm_fields import Writer  # noqa: E402

_EXT = {".pdf": Writer.PDF, ".md": Writer.MD, ".markdown": Writer.MD}
_CONTENT_TYPE = {Writer.PDF: "application/pdf", Writer.MD: "text/markdown"}


def _is_path(value) -> bool:
    return isinstance(value, str) or isinstance(value, os.PathLike)


# ---------------------------------------------------------------- loading

def open_via_gateway(source, load_options):
    """``(DOCX stream, LoadOptions(load_format=DOCX), source LoadFormat)`` to load instead of *source* if it is binary
    DOC/DOT, else None.

    *source* is the first argument of the port's ``Document.__init__``: a DocumentCtorMode, a file name or a stream
    (``...`` when not given). Only an existing file or a stream is looked at; anything else (a blank document, a
    missing file, a URL) is left to the port, which reports it as before.
    """
    if _is_path(source):
        if not os.path.isfile(source):
            return None
    elif not hasattr(source, "read"):
        return None
    options = load_options if isinstance(load_options, aw.loading.LoadOptions) else None
    if not gateway.needs_gateway(source, options):
        return None
    source_format = getattr(options, "load_format", aw.LoadFormat.AUTO)
    if source_format == aw.LoadFormat.AUTO:
        source_format = gateway.detected_format(source)
    data = gateway.docx_bytes_via_foss(source, source_format)
    docx_options = aw.loading.LoadOptions()
    docx_options.load_format = aw.LoadFormat.DOCX
    return io.BytesIO(data), docx_options, source_format


# ---------------------------------------------------------------- saving

def _enum_by_name(foss_enum, value):
    """Port enum member -> FOSS enum member of the same name (both UPPER_SNAKE, as in Aspose.Words via .NET)."""
    return foss_enum[value.name]


def foss_markdown_options(port_options) -> FossMarkdownSaveOptions:
    """Port MarkdownSaveOptions -> FossMarkdownSaveOptions (fields FOSS knows; the rest is ignored)."""
    out = FossMarkdownSaveOptions()
    for name in ("table_content_alignment", "list_export_mode", "link_export_mode", "export_as_html",
                 "empty_paragraph_export_mode"):
        value = getattr(port_options, name, None)
        if value is not None:
            setattr(out, name, _enum_by_name(type(getattr(out, name)), value))
    line_break = getattr(port_options, "line_break_export_mode", None)
    if line_break is not None:  # why: the port spells this enum's members Backslash/Spaces
        out.line_break_export_mode = type(out.line_break_export_mode)(int(line_break))
    out.export_images_as_base64 = bool(getattr(port_options, "export_images_as_base64", False))
    out.images_folder = getattr(port_options, "images_folder", "") or ""
    out.images_folder_alias = getattr(port_options, "images_folder_alias", "") or ""
    encoding = getattr(port_options, "encoding", None)  # str (as in via .NET / FOSS) or a port Encoding
    if isinstance(encoding, str) and encoding:
        out.encoding = encoding
    elif encoding is not None and getattr(encoding, "web_name", None):
        out.encoding = str(encoding.web_name)
    out.export_underline_formatting = bool(getattr(port_options, "export_underline_formatting", False))
    paragraph_break = getattr(port_options, "paragraph_break", None)
    if isinstance(paragraph_break, str) and paragraph_break:
        out.paragraph_break = paragraph_break
    return out


def _bridge_target(target, fmt):
    """(Writer, FOSS options or None) if this save goes through the bridge, else (None, None)."""
    if isinstance(fmt, FossPdfSaveOptions):
        return Writer.PDF, fmt
    if isinstance(fmt, FossMarkdownSaveOptions):
        return Writer.MD, fmt
    if isinstance(fmt, aw.saving.MarkdownSaveOptions):
        return Writer.MD, foss_markdown_options(fmt)
    if isinstance(fmt, aw.SaveFormat):
        return {aw.SaveFormat.PDF: (Writer.PDF, None), aw.SaveFormat.MARKDOWN: (Writer.MD, None)}.get(fmt, (None, None))
    if fmt is ... and _is_path(target):
        return _EXT.get(Path(target).suffix.lower()), None
    return None, None


def save_via_bridge(doc, target, save_format):
    """Save *doc* through the bridge if the target is PDF or Markdown: SaveOutputParameters, else None.

    *target* and *save_format* are the first two arguments of the port's ``Document.save``: a file name or a stream,
    then a SaveFormat, save options or ``...`` (a file name there is the port's private overload: not routed).
    """
    kind, foss_options = _bridge_target(target, ... if save_format is None else save_format)
    if kind is None:
        return None
    from . import api
    writer = api.save_pdf if kind is Writer.PDF else api.save_markdown
    if _is_path(target):
        writer(doc, Path(target), foss_options)
    else:  # stream: FOSS writers take a path
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / f"out.{kind.value}"
            writer(doc, path, foss_options)
            target.write(path.read_bytes())
    return SaveOutputParameters(_CONTENT_TYPE[kind])
