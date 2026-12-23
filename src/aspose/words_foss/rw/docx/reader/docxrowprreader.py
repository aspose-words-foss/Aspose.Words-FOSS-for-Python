from __future__ import annotations
from aspose.words_foss.rw.nrx.nrxtableenum import xml_to_height_rule, xml_to_table_alignment
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.text.height import Height
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.document import warningstrings
else:
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    Height = _lazy_import(globals(), 'Height', 'aspose.words_foss.model.text.height', 'Height')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


def read(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_row_pr(reader, tablePr) is not _fast_paths.DECLINED:
            return
    _read_row_pr_port(reader, tablePr)

def _read_row_pr_port(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xml_reader = reader.xml_reader
    compliance_info = reader.compliance_info

    if reader.load_options.skip_formatting:
        xml_reader.ignore_element_no_warn()
        return

    while xml_reader.read_child("trPr"):
        local_name = xml_reader.local_name
        if local_name == "cnfStyle":
            # This is a calculated "helper" value, ignore.
            xml_reader.ignore_element_no_warn()
        elif local_name == "divId":
            tablePr.set_attr(tableattr.HtmlBlockId, xml_reader.read_int_val())
        elif local_name == "wBefore":
            width_before = xml_reader.read_length(compliance_info)
            tablePr.set_attr(tableattr.WidthBefore, width_before)
            tablePr.set_attr(tableattr.WidthBeforeOriginal, width_before)
        elif local_name == "wAfter":
            width_after = xml_reader.read_length(compliance_info)
            tablePr.set_attr(tableattr.WidthAfter, width_after)
            tablePr.set_attr(tableattr.WidthAfterOriginal, width_after)
        elif local_name == "gridBefore":
            tablePr.set_attr(tableattr.Sys_GridBefore, xml_reader.read_int_val())
        elif local_name == "gridAfter":
            tablePr.set_attr(tableattr.Sys_GridAfter, xml_reader.read_int_val())
        elif local_name == "cantSplit":
            tablePr.set_attr(tableattr.AllowBreakAcrossPages, not xml_reader.read_bool_val())
        elif local_name == "trHeight":
            read_height(tablePr, xml_reader, compliance_info)
        elif local_name == "tblHeader":
            tablePr.set_attr(tableattr.HeadingFormat, xml_reader.read_bool_val())
        elif local_name == "tblCellSpacing":
            cell_spacing = xml_reader.read_cell_spacing(compliance_info)
            if cell_spacing is not None:
                tablePr.set_attr(tableattr.CellSpacing, cell_spacing)
        elif local_name == "jc":
            tablePr.alignment = xml_to_table_alignment(xml_reader.read_val(), compliance_info)
        elif local_name == "trPrChange":
            # WORDSNET-9223: row formatting changes are read here; nodes after trPrChange are ignored.
            DocxAnnotationReader.read_row_pr_format_revision(reader, tablePr)
        elif local_name == "del":
            DocxAnnotationReader.read_edit_revision(reader, tablePr, EditRevisionType.Deletion)
        elif local_name == "ins":
            DocxAnnotationReader.read_edit_revision(reader, tablePr, EditRevisionType.Insertion)
        elif local_name == "hidden":
            tablePr.set_attr(tableattr.Hidden, xml_reader.read_bool_val())
        else:
            xml_reader.ignore_element()


def read_height(tablePr: TablePr, xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_height(tablePr, xmlReader, complianceInfo) is not _fast_paths.DECLINED:
            return
    _read_height_port(tablePr, xmlReader, complianceInfo)

def _read_height_port(tablePr: TablePr, xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
    h_rule = HeightRule.AtLeast
    val = 0

    while xmlReader.move_to_next_attribute():
        local_name = xmlReader.local_name
        if local_name == "hRule":
            h_rule = xml_to_height_rule(xmlReader.value)
        elif local_name == "val":
            # WORDSNET-8026 Word ignores value with leading space.
            # Limit fix to this element for a while.
            if not xmlReader.value.startswith(" "):
                val = xmlReader.get_value_as_twips(complianceInfo)
        else:
            message = warningstrings.UnexpectedAttribute.format(xmlReader.local_name)
            xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, message)

    tablePr.set_attr(tableattr.RowHeight, Height(h_rule, val))
