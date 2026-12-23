from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    HtmlBlock = _lazy_import(globals(), 'HtmlBlock', 'aspose.words_foss.model.formatting.htmlblock', 'HtmlBlock')
    HtmlBlockType = _lazy_import(globals(), 'HtmlBlockType', 'aspose.words_foss.model.formatting.htmlblocktype', 'HtmlBlockType')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase


def read_borders(reader: "NrxDocumentReaderBase", htmlBlock: HtmlBlock) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_div_borders(reader, htmlBlock) is not _fast_paths.DECLINED:
            return
    _read_div_borders_port(reader, htmlBlock)

def _read_div_borders_port(reader: "NrxDocumentReaderBase", htmlBlock: HtmlBlock) -> None:
    xml_reader = reader.xml_reader

    while xml_reader.read_child("divBdr"):
        local_name = xml_reader.local_name
        if local_name == "top":
            htmlBlock.para_pr.set_attr(paraattr.BorderTop, xml_reader.read_border())
        elif local_name == "bottom":
            htmlBlock.para_pr.set_attr(paraattr.BorderBottom, xml_reader.read_border())
        elif local_name == "left":
            htmlBlock.para_pr.set_attr(paraattr.BorderLeft, xml_reader.read_border())
        elif local_name == "right":
            htmlBlock.para_pr.set_attr(paraattr.BorderRight, xml_reader.read_border())
        else:
            xml_reader.ignore_element()


def read_div(reader: "NrxDocumentReaderBase", htmlBlock: HtmlBlock) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_div(reader, htmlBlock) is not _fast_paths.DECLINED:
            return
    _read_div_port(reader, htmlBlock)

def _read_div_port(reader: "NrxDocumentReaderBase", htmlBlock: HtmlBlock) -> None:
    xml_reader = reader.xml_reader
    compliance_info = reader.compliance_info

    while xml_reader.read_child("div"):
        local_name = xml_reader.local_name
        if local_name == "blockQuote":
            htmlBlock.html_block_type = HtmlBlockType.BlockQuote
        elif local_name == "bodyDiv":
            htmlBlock.html_block_type = HtmlBlockType.Body
        elif local_name == "divsChild":
            read_divs(reader, htmlBlock.id)
        elif local_name == "divBdr":
            read_borders(reader, htmlBlock)
        elif local_name == "marLeft":
            htmlBlock.para_pr.set_attr(
                paraattr.HtmlMarginLeft,
                xml_reader.read_val_as_twips(compliance_info),
            )
        elif local_name == "marRight":
            htmlBlock.para_pr.set_attr(
                paraattr.HtmlMarginRight,
                xml_reader.read_val_as_twips(compliance_info),
            )
        elif local_name == "marTop":
            htmlBlock.para_pr.set_attr(
                paraattr.HtmlMarginTop,
                xml_reader.read_val_as_twips(compliance_info),
            )
        elif local_name == "marBottom":
            htmlBlock.para_pr.set_attr(
                paraattr.HtmlMarginBottom,
                xml_reader.read_val_as_twips(compliance_info),
            )
        else:
            xml_reader.ignore_element()


@overload
def read_divs(reader: "NrxDocumentReaderBase", /) -> None: ...
@overload
def read_divs(reader: "NrxDocumentReaderBase", parentId: int, /) -> None: ...
def read_divs(reader: "NrxDocumentReaderBase", parentId: int = ..., /) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_divs(reader, parentId) is not _fast_paths.DECLINED:
            return
    _read_divs_port(reader, parentId)

def _read_divs_port(reader: "NrxDocumentReaderBase", parentId: int = ..., /) -> None:
    if parentId is ...:
        parentId = 0

    xml_reader = reader.xml_reader

    if reader.load_options.skip_formatting:
        xml_reader.ignore_element_no_warn()
        return

    tag_name = xml_reader.local_name
    while xml_reader.read_child(tag_name):
        if xml_reader.local_name == "div":
            html_block = HtmlBlock(xml_reader.read_int_attribute("id", -1))
            html_block.parent_id = parentId
            read_div(reader, html_block)
            html_block.refine()
            reader.document.html_block_collection.add(html_block)
        else:
            xml_reader.ignore_element()


def read_multiple_pages_type(reader: "NrxDocumentReaderBase", docPr: DocPr) -> None:
    xml_reader = reader.xml_reader
    local_name = xml_reader.local_name

    if local_name == "bookFoldPrinting":
        if xml_reader.read_bool_val():
            docPr.MultiplePages = MultiplePagesType.BookFoldPrinting
    elif local_name == "bookFoldRevPrinting":
        if xml_reader.read_bool_val():
            docPr.MultiplePages = MultiplePagesType.BookFoldPrintingReverse
    elif local_name == "mirrorMargins":
        if xml_reader.read_bool_val():
            docPr.MultiplePages = MultiplePagesType.MirrorMargins
    elif local_name == "printTwoOnOne":
        if xml_reader.read_bool_val():
            docPr.MultiplePages = MultiplePagesType.TwoPagesPerSheet
    else:
        xml_reader.ignore_element()


def read_rsids(xmlReader: NrxXmlReader, docPr: DocPr) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_rsids(xmlReader, docPr) is not _fast_paths.DECLINED:
            return
    _read_rsids_port(xmlReader, docPr)

def _read_rsids_port(xmlReader: NrxXmlReader, docPr: DocPr) -> None:
    from aspose.words_foss.model.nrx import nrxxmlutil

    while xmlReader.read_child("rsids"):
        local_name = xmlReader.local_name
        if local_name == "rsidRoot":
            attr_val = xmlReader.read_val()
            # WORDSNET-16208 Do not set document properties when attribute "val" is missed in "rsid" or "rsidRoot".
            if stringutil.has_chars(attr_val):
                docPr.RsidRoot = nrxxmlutil.hex_to_int(attr_val)
        elif local_name == "rsid":
            attr_val = xmlReader.read_val()
            if stringutil.has_chars(attr_val):
                docPr.Rsids.add(nrxxmlutil.hex_to_int(attr_val))
        else:
            # Ignore.
            pass
