from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.formatting.htmlblockcollection import HtmlBlockCollection
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import paraattr
else:
    HtmlBlockType = _lazy_import(globals(), 'HtmlBlockType', 'aspose.words_foss.model.formatting.htmlblocktype', 'HtmlBlockType')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')


def write_div(builder: NrxXmlBuilder, htmlBlockCollection: HtmlBlockCollection, htmlBlock: HtmlBlock) -> None:
    builder.start_element("w:div")
    builder.write_attribute("w:id", htmlBlock.id)

    if htmlBlock.html_block_type != HtmlBlockType.Div:
        builder.write_bool_val_explicit(
            "w:blockQuote" if htmlBlock.html_block_type == HtmlBlockType.BlockQuote else "w:bodyDiv",
            True,
        )

    paraPr = htmlBlock.para_pr
    builder.write_val("w:marLeft", paraPr.fetch_attr(paraattr.HtmlMarginLeft))
    builder.write_val("w:marRight", paraPr.fetch_attr(paraattr.HtmlMarginRight))
    builder.write_val("w:marTop", paraPr.fetch_attr(paraattr.HtmlMarginTop))
    builder.write_val("w:marBottom", paraPr.fetch_attr(paraattr.HtmlMarginBottom))

    builder.start_element("w:divBdr")

    builder.write_border("w:top", paraPr.border_top)
    builder.write_border("w:left", paraPr.border_left)
    builder.write_border("w:bottom", paraPr.border_bottom)
    builder.write_border("w:right", paraPr.border_right)

    builder.end_element()

    if htmlBlock.has_child:
        builder.start_element("w:divsChild")

        write_div_child(builder, htmlBlockCollection, htmlBlock.id)

        builder.end_element("w:divsChild")

    builder.end_element()


def write_div_child(builder: NrxXmlBuilder, htmlBlockCollection: HtmlBlockCollection, parentId: int) -> None:
    i = 0
    while i < htmlBlockCollection.count:
        htmlBlock = htmlBlockCollection.get_html_block_by_index(i)

        if htmlBlock.parent_id == parentId:
            write_div(builder, htmlBlockCollection, htmlBlock)
        i += 1


def write_divs(doc: Document, builder: NrxXmlBuilder) -> None:
    if doc.html_block_collection.count == 0:
        return

    builder.start_element("w:divs")

    write_div_child(builder, doc.html_block_collection, 0)

    builder.end_element("w:divs")


def write_rsids(docPr: DocPr, builder: NrxXmlBuilder, sf: SaveFormat) -> None:

    prefix = "w" if sf == SaveFormat.Docx else "wsp"  # WordML

    builder.start_element(f"{prefix}:rsids")
    builder.write_val(f"{prefix}:rsidRoot", nrxxmlutil.int_to_hex(docPr.RsidRoot))
    i = 0
    while i < docPr.Rsids.count:
        builder.write_val(f"{prefix}:rsid", nrxxmlutil.int_to_hex(docPr.Rsids[i]))
        i += 1
    builder.end_element()