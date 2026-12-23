from __future__ import annotations
from typing import overload

from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxtablestylelookreader
    from aspose.words_foss.rw.nrx import nrxtableenum
    from aspose.words_foss.rw.nrx import nrxtableutil
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.styles import styletype
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    docxtablestylelookreader = _lazy_import(globals(), 'docxtablestylelookreader', 'aspose.words_foss.rw.docx.reader', 'docxtablestylelookreader')
    nrxtableenum = _lazy_import(globals(), 'nrxtableenum', 'aspose.words_foss.rw.nrx', 'nrxtableenum')
    nrxtableutil = _lazy_import(globals(), 'nrxtableutil', 'aspose.words_foss.rw.nrx', 'nrxtableutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    styletype = _lazy_import(globals(), 'styletype', 'aspose.words_foss.model.styles', 'styletype')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')


def read_borders(xmlReader: NrxXmlReader, tablePr: TablePr, cInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_table_borders(xmlReader, tablePr, cInfo) is not _fast_paths.DECLINED:
            return
    _read_table_borders_port(xmlReader, tablePr, cInfo)

def _read_table_borders_port(xmlReader: NrxXmlReader, tablePr: TablePr, cInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.read_child("tblBorders"):
        localName = xmlReader.local_name
        if localName == "top":
            tablePr.set_attr(tableattr.BorderTop, xmlReader.read_border())
        elif localName == "left":
            tablePr.set_attr(tableattr.BorderLeft, xmlReader.read_border())
        elif localName == "start":  # iso 29500
            cInfo.mark_as_iso_transitional()
            tablePr.set_attr(tableattr.BorderLeft, xmlReader.read_border())
        elif localName == "bottom":
            tablePr.set_attr(tableattr.BorderBottom, xmlReader.read_border())
        elif localName == "right":
            tablePr.set_attr(tableattr.BorderRight, xmlReader.read_border())
        elif localName == "end":  # iso29500
            cInfo.mark_as_iso_transitional()
            tablePr.set_attr(tableattr.BorderRight, xmlReader.read_border())
        elif localName == "insideH":
            tablePr.set_attr(tableattr.BorderHorizontal, xmlReader.read_border())
        elif localName == "insideV":
            tablePr.set_attr(tableattr.BorderVertical, xmlReader.read_border())
        else:
            xmlReader.ignore_element()


def read_margins(xmlReader: NrxXmlReader, tablePr: TablePr, cInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_table_margins(xmlReader, tablePr, cInfo) is not _fast_paths.DECLINED:
            return
    _read_table_margins_port(xmlReader, tablePr, cInfo)

def _read_table_margins_port(xmlReader: NrxXmlReader, tablePr: TablePr, cInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.read_child("tblCellMar"):
        localName = xmlReader.local_name
        if localName == "top":
            tablePr.top_padding = xmlReader.read_length_in_twips(cInfo)
        elif localName == "left":
            tablePr.left_padding = xmlReader.read_length_in_twips(cInfo)
        elif localName == "start":  # iso29500
            cInfo.mark_as_iso_transitional()
            tablePr.left_padding = xmlReader.read_length_in_twips(cInfo)
        elif localName == "bottom":
            tablePr.bottom_padding = xmlReader.read_length_in_twips(cInfo)
        elif localName == "right":
            tablePr.right_padding = xmlReader.read_length_in_twips(cInfo)
        elif localName == "end":  # iso29500
            cInfo.mark_as_iso_transitional()
            tablePr.right_padding = xmlReader.read_length_in_twips(cInfo)
        else:
            xmlReader.ignore_element()


def read_style_tbl_pr(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    read_tbl_pr(reader, tablePr, True)


def read_table_layout_if_exists(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xmlReader = reader.xml_reader
    tagName = xmlReader.local_name

    while xmlReader.read_child(tagName):
        if xmlReader.local_name == "tblLayout":
            read_tbl_layout(xmlReader, tablePr)
        else:
            xmlReader.ignore_element_no_warn()


def read_tbl_layout(xmlReader: NrxXmlReader, tablePr: TablePr) -> None:
    while xmlReader.move_to_next_attribute():
        localName = xmlReader.local_name
        if localName == "type":
            # RK In the OOXML spec there it is not clear whether the value is "auto" or "autofit" so work from the opposite.
            tablePr.set_attr(tableattr.AllowAutoFit, xmlReader.value != "fixed")


@overload
def read_tbl_pr(reader: NrxDocumentReaderBase, tablePr: TablePr, /) -> None: ...
@overload
def read_tbl_pr(reader: NrxDocumentReaderBase, tablePr: TablePr, isStyle: bool, /) -> None: ...
def read_tbl_pr(reader: NrxDocumentReaderBase, tablePr: TablePr, isStyle: bool = ..., /) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_tbl_pr(reader, tablePr, False if isStyle is ... else isStyle) is not _fast_paths.DECLINED:
            return
    _read_tbl_pr_port(reader, tablePr, isStyle)

def _read_tbl_pr_port(reader: NrxDocumentReaderBase, tablePr: TablePr, isStyle: bool = ..., /) -> None:
    if isStyle is ...:
        isStyle = False

    xmlReader = reader.xml_reader
    complianceInfo = reader.compliance_info
    xmlReader.move_to_element()

    if reader.load_options.skip_formatting:
        # WORDSNET-13301 Table layout type should be read to determine if merged cells should be combined.
        # Otherwise, different text may be returned in the skip-formatting mode.
        read_table_layout_if_exists(reader, tablePr)
        return

    tagName = xmlReader.local_name
    while xmlReader.read_child(tagName):
        localName = xmlReader.local_name
        if localName == "tblStyle":
            istd = reader.resolve_style_id_to_istd(xmlReader.read_val(), styleindex.TableNormal)
            tablePr.istd = istd
        elif localName == "tblpPr":
            # MS-OI29500 17.7.6.4.
            # Word does not allow tblpPr element to be children of the tblPr element in style table properties.
            if not isStyle:
                read_tblp_pr(xmlReader, tablePr, complianceInfo)
        elif localName == "tblOverlap":
            if xmlReader.read_val() == "never":
                tablePr.set_attr(tableattr.AllowOverlap, False)
        elif localName == "bidiVisual":
            tablePr.set_attr(tableattr.Bidi, xmlReader.read_bool_val())
        elif localName == "tblStyleRowBandSize":
            tablePr.set_attr(tableattr.StyleRowBandSize, xmlReader.read_int_val())
        elif localName == "tblStyleColBandSize":
            tablePr.set_attr(tableattr.StyleColBandSize, xmlReader.read_int_val())
        else:
            read_tbl_pr_common(reader, tablePr)

    # WORDSNET-22587 When TableNormal is not default paragraph style and there is no style defined at the table,
    # Word applies default style to this table explicitly.
    if not isStyle:
        reader.apply_default_style(tablePr, styletype.StyleType.Table)


def read_tbl_pr_common(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    if _fast_paths.ENABLED:
        if _fast_props.read_tbl_pr_common(reader, tablePr) is not _fast_paths.DECLINED:
            return
    _read_tbl_pr_common_port(reader, tablePr)

def _read_tbl_pr_common_port(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xmlReader = reader.xml_reader
    localName = xmlReader.local_name
    if localName == "tblW":
        tablePr.set_attr(tableattr.PreferredWidth, xmlReader.read_length(reader.compliance_info))
    elif localName == "jc":
        tablePr.alignment = nrxtableenum.xml_to_table_alignment(xmlReader.read_val(), reader.compliance_info)
    elif localName == "tblCellSpacing":
        cellSpacing = xmlReader.read_cell_spacing(reader.compliance_info)
        if cellSpacing is not None:
            tablePr.set_attr(tableattr.CellSpacing, cellSpacing)
    elif localName == "tblInd":
        tablePr.set_attr(tableattr.LeftIndent, xmlReader.read_length_in_twips(reader.compliance_info))
    elif localName == "tblBorders":
        read_borders(xmlReader, tablePr, reader.compliance_info)
    elif localName == "shd":
        tablePr.set_attr(tableattr.Shading, xmlReader.read_shading())
    elif localName == "tblLayout":
        read_tbl_layout(xmlReader, tablePr)
    elif localName == "tblCellMar":
        read_margins(xmlReader, tablePr, reader.compliance_info)
    elif localName == "tblLook":
        tablePr.set_attr(
            tableattr.StyleOptions,
            docxtablestylelookreader.read_table_style_look(xmlReader, reader.compliance_info),
        )
    elif localName == "tblPrChange" or localName == "tblPrExChange":
        # tblPrChange occurs when reading tbl.tblPr; tblPrExChange occurs when reading tr.tblPrEx
        DocxAnnotationReader.read_table_pr_format_revision(reader, tablePr)
    elif localName == "tblDescription":
        tablePr.description = xmlReader.read_val()
    elif localName == "tblCaption":
        tablePr.title = xmlReader.read_val()
    else:
        xmlReader.ignore_element()


def read_tbl_pr_ex(reader: NrxDocumentReaderBase, tablePr: TablePr) -> None:
    xmlReader = reader.xml_reader

    if reader.load_options.skip_formatting:
        xmlReader.ignore_element_no_warn()
        return

    while xmlReader.read_child("tblPrEx"):
        read_tbl_pr_common(reader, tablePr)


def read_tblp_pr(xmlReader: NrxXmlReader, tablePr: TablePr, complianceInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.move_to_next_attribute():
        localName = xmlReader.local_name
        if localName == "leftFromText":
            tablePr.set_attr(tableattr.FrameDistanceFromLeft, xmlReader.get_value_as_twips(complianceInfo))
        elif localName == "rightFromText":
            tablePr.set_attr(tableattr.FrameDistanceFromRight, xmlReader.get_value_as_twips(complianceInfo))
        elif localName == "topFromText":
            tablePr.set_attr(tableattr.FrameDistanceFromTop, xmlReader.get_value_as_twips(complianceInfo))
        elif localName == "bottomFromText":
            tablePr.set_attr(tableattr.FrameDistanceFromBottom, xmlReader.get_value_as_twips(complianceInfo))
        elif localName == "vertAnchor":
            tablePr.set_attr(
                tableattr.RelativeVerticalPosition,
                styleconvertutil.xml_to_relative_vertical_position(xmlReader.value),
            )
        elif localName == "horzAnchor":
            tablePr.set_attr(
                tableattr.RelativeHorizontalPosition,
                styleconvertutil.xml_to_table_relative_horizontal_position(xmlReader.value),
            )
        elif localName == "tblpXSpec":
            tablePr.set_attr(
                tableattr.HorizontalAlignment,
                styleconvertutil.xml_to_horizontal_alignment(xmlReader.value),
            )
        elif localName == "tblpX":
            nrxtableutil.set_position_attribute(
                tablePr, tableattr.FrameLeft, xmlReader.get_value_as_twips(complianceInfo)
            )
        elif localName == "tblpYSpec":
            tablePr.set_attr(
                tableattr.VerticalAlignment,
                styleconvertutil.xml_to_vertical_alignment(xmlReader.value),
            )
        elif localName == "tblpY":
            nrxtableutil.set_position_attribute(
                tablePr, tableattr.FrameTop, xmlReader.get_value_as_twips(complianceInfo)
            )
        else:
            pass