"""Entry points of the integrated pipeline. The port's Document uses them itself (patched ``Document.__init__`` /
``save`` -> ``routing``), so ``aw.Document(path)`` / ``doc.save("x.pdf")`` give the same result; these functions are
the explicit form for scripts.

    load(source)          -> port Document   (DOCX/DOCM/DOTX/MD/TXT by the port, binary DOC/DOT (also as .rtf)
                                              via the DOCX gateway; routed by detected content, not by extension)
    save_pdf(doc, path)   -> PDF             (port Document -> pre-render bridge -> FOSS pdf_writer)
    save_markdown(doc, path[, options])
                          -> Markdown        (port Document -> pre-render bridge -> FOSS md_writer)

Markdown goes through the LDM like PDF: the FOSS writer exports images, field results and formulas, which the
port's own Markdown writer does not (defects/DEF-01, DEF-09, DEF-15).

Target architecture: PLAN.md section 1.
"""
from __future__ import annotations

from pathlib import Path

from . import gateway, prerender
from .ldm_fields import Writer

import aspose.words_foss as aw  # port

# Kept for scripts that only know file names (compare_md); routing itself is by detected content.
GATEWAY_EXTS = {".doc", ".dot", ".rtf"}


def load(source, load_options=None):
    """Path or stream -> port Document. Binary DOC/DOT (detected by content) go through the DOCX gateway."""
    if gateway.needs_gateway(source, load_options):
        return gateway.load_via_foss(source, getattr(load_options, "load_format", None))
    src = str(source) if hasattr(source, "__fspath__") else source
    return aw.Document(src, load_options) if load_options is not None else aw.Document(src)


def save_pdf(doc, path, options=None) -> None:
    from aspose.words_foss.pdf_writer import LdmPdfWriter  # FOSS; imported on the first PDF save only
    LdmPdfWriter(options).write(prerender.to_ldm(doc, writer=Writer.PDF), Path(path))


def save_markdown(doc, path, options=None) -> None:
    """options: FossMarkdownSaveOptions (aspose.words_foss.foss_saving) or None.

    Same code path as FossDocument.save(path, SaveFormat.MARKDOWN): option mapping, image files next to `path`,
    encoding and newline handling all come from FOSS (_save_as_markdown does not use `self`).
    """
    from aspose.words_foss.document import FossDocument  # FOSS; imported on the first Markdown save only
    # OfficeMath as text: the default (and only supported) Markdown OfficeMathExportMode.
    embed = options is not None and (options.export_images_as_base64 or bool(options.images_folder))
    ldm_doc = prerender.to_ldm(doc, math_as_text=True, writer=Writer.MD, link_local_images=not embed)
    FossDocument._save_as_markdown(None, Path(path), ldm_doc, options)
