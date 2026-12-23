from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.table import Table
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_body
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxhyperlinkreader import DocxHyperlinkReader
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader
    from aspose.words_foss.rw.docx.reader.docxsmarttagreader import DocxSmartTagReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.rw.docx.reader import docxbookmarkreader
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss.rw.docx.reader import docxrowreader
    from aspose.words_foss.rw.docx.reader import docxtableprreader
    from aspose.words_foss.rw.nrx.reader import nrxeditablerangesreader
    from aspose.words_foss.rw.nrx import nrxtablegrid
    from aspose.words_foss.model.formatting import tableattr
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    DocxHyperlinkReader = _lazy_import(globals(), 'DocxHyperlinkReader', 'aspose.words_foss.rw.docx.reader.docxhyperlinkreader', 'DocxHyperlinkReader')
    DocxInlineReader = _lazy_import(globals(), 'DocxInlineReader', 'aspose.words_foss.rw.docx.reader.docxinlinereader', 'DocxInlineReader')
    DocxParaPrReader = _lazy_import(globals(), 'DocxParaPrReader', 'aspose.words_foss.rw.docx.reader.docxparaprreader', 'DocxParaPrReader')
    DocxParaReader = _lazy_import(globals(), 'DocxParaReader', 'aspose.words_foss.rw.docx.reader.docxparareader', 'DocxParaReader')
    DocxRunPrReader = _lazy_import(globals(), 'DocxRunPrReader', 'aspose.words_foss.rw.docx.reader.docxrunprreader', 'DocxRunPrReader')
    DocxSectPrReader = _lazy_import(globals(), 'DocxSectPrReader', 'aspose.words_foss.rw.docx.reader.docxsectprreader', 'DocxSectPrReader')
    DocxSmartTagReader = _lazy_import(globals(), 'DocxSmartTagReader', 'aspose.words_foss.rw.docx.reader.docxsmarttagreader', 'DocxSmartTagReader')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    docxbookmarkreader = _lazy_import(globals(), 'docxbookmarkreader', 'aspose.words_foss.rw.docx.reader', 'docxbookmarkreader')
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')
    docxrowreader = _lazy_import(globals(), 'docxrowreader', 'aspose.words_foss.rw.docx.reader', 'docxrowreader')
    docxtableprreader = _lazy_import(globals(), 'docxtableprreader', 'aspose.words_foss.rw.docx.reader', 'docxtableprreader')
    nrxeditablerangesreader = _lazy_import(globals(), 'nrxeditablerangesreader', 'aspose.words_foss.rw.nrx.reader', 'nrxeditablerangesreader')
    nrxtablegrid = _lazy_import(globals(), 'nrxtablegrid', 'aspose.words_foss.rw.nrx', 'nrxtablegrid')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


def clone_table_attributes(srcTable: Table, dstTable: Table) -> None:
    table_grid_key = tableattr.Sys_TableGrid
    table_grid_key2 = tableattr.Sys_TableGridForNewAlgorithm

    # AM. This should be done by ExpandTo but TableGrid is not IComplexAttr and
    # have to be cloned manually.
    src_table_grid = srcTable.table_pr[table_grid_key]
    if src_table_grid is not None:
        dst_table_grid = IntList()
        dst_table_grid.add_range(src_table_grid)
        dstTable.table_pr.set_attr(table_grid_key, dst_table_grid)

    src_table_grid2 = srcTable.table_pr[table_grid_key2]
    if src_table_grid2 is not None:
        dstTable.table_pr.set_attr(table_grid_key2, src_table_grid2.deep_clone_complex_attr())


def read(reader: NrxDocumentReaderBase) -> None:
    reader.add_and_push_container(Table(reader.document))

    table_pr = TablePr()
    # WORDSNET-9225 This property should be 'true' by default.
    table_pr.allow_auto_fit = True

    table = reader.cur_container
    reader.flush_pending_markup(table)

    read_children(reader, table_pr)

    reader.pop_container(NodeType.Table)

    # WORDSNET-27404 Perform correction of floating table alignment.
    # AM. I do not quite understand MS Word logic here and made fix as narrow as possible.
    if table_pr.alignment == TableAlignment.Center and table_pr.contains(tableattr.FrameLeft):
        table.set_attr_on_all_rows_no_override(tableattr.HorizontalAlignment, HorizontalAlignment.Center)

    if not reader.load_options.skip_formatting:
        reader.fix_missing_table_normal_if_needed(table)


def read_child(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xml_reader = reader.xml_reader
    compliance_info = reader.compliance_info
    local_name = xml_reader.local_name

    if local_name == "tblPr":
        docxtableprreader.read_tbl_pr(reader, tablePr)
    elif local_name == "tblGrid":
        if reader.load_options.skip_formatting:
            xml_reader.ignore_element_no_warn()
        else:
            # AM. If we read this element I think current container must be Table.
            nrxtablegrid.read_tbl_grid(xml_reader, reader.cur_container.table_pr, compliance_info)
    elif local_name == "p":
        read_paragraph(reader)
    elif local_name == "tr":
        docxrowreader.read(reader, tablePr)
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
    elif local_name in ("customXmlDelRangeStart", "customXmlInsRangeStart"):
        DocxAnnotationReader.read_custom_xml_edit_revision(reader)
    elif local_name in ("customXmlMoveFromRangeStart", "customXmlMoveToRangeStart"):
        DocxAnnotationReader.read_custom_xml_move_revision(reader)
    elif local_name in ("customXmlDelRangeEnd", "customXmlInsRangeEnd",
                        "customXmlMoveFromRangeEnd", "customXmlMoveToRangeEnd"):
        DocxAnnotationReader.clear_custom_xml_revision(reader)
    elif local_name == "sdt":
        sdt_reader = docxreaderfactory.create_row_level_sdt_reader(tablePr)
        sdt_reader.read(reader)
    elif local_name == "customXml":
        container = reader.cur_container
        child_count = container.count

        custom_xml_reader = docxreaderfactory.create_row_level_custom_xml_reader(tablePr)
        custom_xml_reader.read(reader)

        # WORDSNET-18395 If a table contains an empty customXml element on row level, MS Word divides the table
        # into two ones and inserts a paragraph between.
        if container is reader.cur_container and child_count == container.count:
            cur_table = reader.cur_container

            reader.pop_container(NodeType.Table)
            reader.add_and_push_container(Paragraph(reader.document))
            reader.pop_container(NodeType.Paragraph)

            new_table = Table(reader.document)
            clone_table_attributes(cur_table, new_table)

            reader.add_and_push_container(new_table)
    elif local_name == "moveFromRangeStart":
        DocxAnnotationReader.read_move_range_start(reader, True)
    elif local_name == "moveFromRangeEnd":
        DocxAnnotationReader.read_move_range_end(reader, True)
    elif local_name == "moveToRangeStart":
        DocxAnnotationReader.read_move_range_start(reader, False)
    elif local_name == "moveToRangeEnd":
        DocxAnnotationReader.read_move_range_end(reader, False)
    else:
        # DD: there seem to be other elements that we dont support, e.g. formulas, that require this ReadChildren.
        read_children(reader, tablePr)


def read_children(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    if _fast_paths.ENABLED:
        if _fast_body.read_table_children(reader, tablePr) is not _fast_paths.DECLINED:
            return
    _read_table_children_port(reader, tablePr)

def _read_table_children_port(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xml_reader = reader.xml_reader
    xml_reader.move_to_element()
    tag_name = xml_reader.local_name
    while xml_reader.read_child(tag_name):
        read_child(reader, tablePr)


def read_paragraph(reader: NrxDocumentReaderBase) -> None:
    # Break current table.
    reader.pop_container(NodeType.Table)

    # Resiliently reads paragraph.
    para_reader = DocxParaReader(
        DocxParaPrReader(DocxRunPrReader(), DocxSectPrReader()),
        DocxInlineReader(DocxHyperlinkReader(), DocxSmartTagReader()))
    para_reader.read(reader)

    # And start new table.
    reader.add_and_push_container(Table(reader.document))