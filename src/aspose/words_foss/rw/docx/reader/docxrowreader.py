from __future__ import annotations
from aspose.words_foss.model.tables import cell
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_body
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.rw.docx.reader import docxannotationreader
    from aspose.words_foss.rw.docx.reader import docxbookmarkreader
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss.rw.docx.reader import docxrowprreader
    from aspose.words_foss.rw.docx.reader import docxtableprreader
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.rw.nrx.reader import nrxeditablerangesreader
    from aspose.words_foss.rw.nrx import nrxtablegrid
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.tables import row as row_mod
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    docxannotationreader = _lazy_import(globals(), 'docxannotationreader', 'aspose.words_foss.rw.docx.reader', 'docxannotationreader')
    docxbookmarkreader = _lazy_import(globals(), 'docxbookmarkreader', 'aspose.words_foss.rw.docx.reader', 'docxbookmarkreader')
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')
    docxrowprreader = _lazy_import(globals(), 'docxrowprreader', 'aspose.words_foss.rw.docx.reader', 'docxrowprreader')
    docxtableprreader = _lazy_import(globals(), 'docxtableprreader', 'aspose.words_foss.rw.docx.reader', 'docxtableprreader')
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')
    nrxeditablerangesreader = _lazy_import(globals(), 'nrxeditablerangesreader', 'aspose.words_foss.rw.nrx.reader', 'nrxeditablerangesreader')
    nrxtablegrid = _lazy_import(globals(), 'nrxtablegrid', 'aspose.words_foss.rw.nrx', 'nrxtablegrid')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    row_mod = _lazy_import(globals(), 'row_mod', 'aspose.words_foss.model.tables', 'row')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


def read(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    if _fast_paths.ENABLED:
        if _fast_body.read_row(reader, tablePr) is not _fast_paths.DECLINED:
            return
    _read_row_port(reader, tablePr)

def _read_row_port(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    rowPr = attrcollectionextension.clone(tablePr)
    row = row_mod.Row(reader.document, rowPr)
    reader.add_and_push_container(row)

    # Read attributes.
    if not reader.load_options.skip_formatting:
        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            # The reading code below is not full because not all rsid attributes are in the model now.
            local_name = xml_reader.local_name
            if local_name == "rsidTr":
                rsid = nrxxmlutil.try_hex_to_int(xml_reader.value)
                if rsid != -2147483648:
                    rowPr.set_attr(tableattr.RsidTr, rsid)
            elif local_name == "paraId":
                row.para_id = nrxxmlutil.try_hex_to_int(xml_reader.value)
            elif local_name == "textId":
                row.text_id = nrxxmlutil.try_hex_to_int(xml_reader.value)

    read_children(reader, rowPr)
    reader.flush_pending_paragraphs(row)

    # WORDSNET-19201 Flush formatting collected outside 'tr' element.
    if reader.GlobalRowPr.count > 0:
        reader.GlobalRowPr.expand_to(rowPr)
        reader.GlobalRowPr.clear()

    reader.pop_container(nodetype.NodeType.Row)

    if not reader.load_options.skip_formatting:
        nrxtablegrid.table_grid_to_cell_widths(row, reader.TablesWithMissedTableGrid)


def read_child(reader: NrxDocumentReaderBase, rowPr: TablePr) -> None:
    xml_reader = reader.xml_reader
    local_name = xml_reader.local_name
    if local_name == "tblPrEx":
        docxtableprreader.read_tbl_pr_ex(reader, rowPr)
    elif local_name == "trPr":
        docxrowprreader.read(reader, rowPr)
    elif local_name == "tc":
        docxreaderfactory.cell_reader().read(reader)

        # WORDSNET-24470 Flush pending paragraphs to a first occurred cell.
        cur_container = reader.cur_container
        if cur_container is not None and cur_container.node_type == nodetype.NodeType.Row:
            reader.flush_pending_paragraphs(cur_container.last_cell)
    elif local_name == "bookmarkStart":
        docxbookmarkreader.read_start(reader)
    elif local_name == "bookmarkEnd":
        docxbookmarkreader.read_end(reader)
    elif local_name == "commentRangeStart":
        docxcommentsreader.read_comment_range_start(reader)
    elif local_name == "commentRangeEnd":
        docxcommentsreader.read_comment_range_end(reader)
    elif local_name == "permStart":
        nrxeditablerangesreader.read_editable_range_start(reader)
    elif local_name == "permEnd":
        nrxeditablerangesreader.read_editable_range_end(reader)
    elif local_name == "moveFromRangeStart":
        docxannotationreader.DocxAnnotationReader.read_move_range_start(reader, True)
    elif local_name == "moveFromRangeEnd":
        docxannotationreader.DocxAnnotationReader.read_move_range_end(reader, True)
    elif local_name == "moveToRangeStart":
        docxannotationreader.DocxAnnotationReader.read_move_range_start(reader, False)
    elif local_name == "moveToRangeEnd":
        docxannotationreader.DocxAnnotationReader.read_move_range_end(reader, False)
    elif local_name in ("customXmlDelRangeStart", "customXmlInsRangeStart"):
        docxannotationreader.DocxAnnotationReader.read_custom_xml_edit_revision(reader)
    elif local_name in ("customXmlMoveFromRangeStart", "customXmlMoveToRangeStart"):
        docxannotationreader.DocxAnnotationReader.read_custom_xml_move_revision(reader)
    elif local_name in (
        "customXmlDelRangeEnd",
        "customXmlInsRangeEnd",
        "customXmlMoveFromRangeEnd",
        "customXmlMoveToRangeEnd",
    ):
        docxannotationreader.DocxAnnotationReader.clear_custom_xml_revision(reader)
    elif local_name == "sdt":
        sdt_reader = docxreaderfactory.create_cell_level_sdt_reader(rowPr)
        sdt_reader.read(reader)
    elif local_name == "customXml":
        custom_xml_reader = docxreaderfactory.create_cell_level_custom_xml_reader(rowPr)
        custom_xml_reader.read(reader)
    elif local_name == "p":
        # Resiliency.
        read_pending_paragraphs(reader)
    else:
        # DD: there seem to be other elements that we dont support, e.g. formulas, that require this ReadChildren.
        read_children(reader, rowPr)


def read_children(reader: NrxDocumentReaderBase, rowPr: TablePr) -> None:
    if _fast_paths.ENABLED:
        if _fast_body.read_row_children(reader, rowPr) is not _fast_paths.DECLINED:
            return
    _read_row_children_port(reader, rowPr)

def _read_row_children_port(reader: NrxDocumentReaderBase, rowPr: TablePr) -> None:
    xml_reader = reader.xml_reader
    xml_reader.move_to_element()
    tag_name = xml_reader.local_name
    while xml_reader.read_child(tag_name):
        read_child(reader, rowPr)


def read_pending_paragraphs(reader: NrxDocumentReaderBase) -> None:
    # Read unexpected paragraph from the cell level to the temporary container.
    tmp_cell = cell.Cell(reader.document)
    reader.add_and_push_container(tmp_cell)

    docxreaderfactory.story_reader().read_child(reader)

    reader.pop_container(nodetype.NodeType.Cell)

    # Just the one paragraph expected.
    reader.add_pending_paragraph(tmp_cell.first_paragraph)
    tmp_cell.remove()