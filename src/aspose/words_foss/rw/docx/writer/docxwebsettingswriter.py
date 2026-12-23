from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx import docxdopenum
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.settings.webtarget import WebTarget
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.nrx.writer import nrxframesetwriter
    from aspose.words_foss.rw.nrx.writer import nrxsettingswriter
    from aspose.words_foss.model.settings.docpr import DocPr
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxframesetwriter = _lazy_import(globals(), 'nrxframesetwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxframesetwriter')
    nrxsettingswriter = _lazy_import(globals(), 'nrxsettingswriter', 'aspose.words_foss.rw.nrx.writer', 'nrxsettingswriter')
    DocPr = _lazy_import(globals(), 'DocPr', 'aspose.words_foss.model.settings.docpr', 'DocPr')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase


def write(writer: DocxDocumentWriterBase, hasHtmlBlockReferences: bool) -> None:
    doc = writer.document
    doc_pr = doc.doc_pr

    builder = writer.create_child_part_and_builder(
        "webSettings.xml",
        docxcontenttype.WebSettings,
        writer.rel_types.web_settings,
    )
    builder.start_web_settings_document_part()

    # Write PgpInfo for main document only.
    if doc.node_type == NodeType.Document and hasHtmlBlockReferences:
        nrxsettingswriter.write_divs(doc, builder)

    builder.write_val("w:encoding", doc_pr.WebPageEncoding)

    # Write document frames only for the main document.
    if doc.node_type == NodeType.Document:
        nrxframesetwriter.write(doc, builder, True, writer.rel_types.frameset)

    if doc_pr.OptimizeForBrowser:
        builder.start_element("w:optimizeForBrowser")
        # if iso29500 or later,
        if writer.compliance != OoxmlComplianceCore.Ecma376 and doc_pr.WebTarget != WebTarget.None_:
            builder.write_attribute(
                "target", docxdopenum.web_target_to_docx(doc_pr.WebTarget)
            )
        builder.end_element()
    builder.write_val_if_true("w:relyOnVML", doc_pr.RelyOnVml)
    builder.write_val_if_true("w:allowPNG", doc_pr.AllowPng)
    builder.write_val_if_true("w:doNotRelyOnCSS", doc_pr.DoNotRelyOnCss)
    builder.write_val_if_true("w:doNotSaveAsSingleFile", doc_pr.DoNotSaveWebPagesAsSingleFile)
    builder.write_val_if_true("w:doNotOrganizeInFolder", doc_pr.DoNotOrganizeInFolder)
    builder.write_val_if_true("w:doNotUseLongFileNames", doc_pr.DoNotUseLongFileNames)
    if doc_pr.PixelsPerInch != DocPr.PixelsPerInchDefault:
        builder.write_val("w:pixelsPerInch", doc_pr.PixelsPerInch)
    if doc_pr.TargetScreenSize != DocPr.TargetScreenSizeDefault:
        builder.write_val(
            "w:targetScreenSz",
            styleconvertutil.screen_size_to_xml(doc_pr.TargetScreenSize),
        )

    builder.end_document()  # w:webSettings