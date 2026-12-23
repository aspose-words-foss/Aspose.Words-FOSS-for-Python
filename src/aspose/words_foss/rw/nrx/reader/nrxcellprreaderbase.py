from __future__ import annotations
from aspose.words_foss.model.formatting.cellattr import BottomPadding, FitText, HideMark, HorizontalMerge, LeftPadding, Orientation, PreferredWidth, RightPadding, Shading, Sys_CellSpan, TopPadding, VerticalAlignment, VerticalMerge, WrapText
from aspose.words_foss.rw.nrx.nrxtableenum import xml_to_cell_merge, xml_to_cell_vertical_alignment
from aspose.words_foss.model.styles.styleconvertutil import xml_to_text_orientation
from aspose.words_foss.model.formatting.tableattr import HeadingFormat
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_props
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxparareaderbase import NrxParaReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.nrx.nrxxmlutil import border_name_to_cell_attr
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    border_name_to_cell_attr = _lazy_import(globals(), 'border_name_to_cell_attr', 'aspose.words_foss.model.nrx.nrxxmlutil', 'border_name_to_cell_attr')


class NrxCellPrReaderBase:
    def __init__(self, paraReader: NrxParaReaderBase) -> None:
        self.__para_reader: NrxParaReaderBase = paraReader

    def read(self, reader: NrxDocumentReaderBase, cellPr: CellPr) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_cell_pr(self, reader, cellPr) is not _fast_paths.DECLINED:
                return
        self._read_cell_pr_port(reader, cellPr)

    def _read_cell_pr_port(self, reader: NrxDocumentReaderBase, cellPr: CellPr) -> None:
        xml_reader = reader.xml_reader
        xml_reader.move_to_element()

        if reader.load_options.skip_formatting:
            # WORDSNET-13301 Text of second and later cells of a merged cell range in fixed table layout was included
            # in extracted text, although it should not be displayed.
            NrxCellPrReaderBase.read_h_merge_only(xml_reader, cellPr)
            return

        tag_name = xml_reader.local_name

        while xml_reader.read_child(tag_name):
            tag = xml_reader.local_name
            if tag == "cnfStyle":
                # This is a calculated "helper" value, ignore.
                xml_reader.ignore_element_no_warn()
            elif tag == "tcW":
                cellPr.set_preferred_width_and_width(xml_reader.read_length(reader.compliance_info))
            elif tag == "gridSpan":
                # WORDSNET-22961 In accordance with [MS-OI29500] Word treats a gridSpan of 0 the same as a grid span of 1.
                grid_span = xml_reader.read_int_val()
                cellPr.set_attr(Sys_CellSpan, 1 if grid_span == 0 else grid_span)
            elif tag in ("hmerge", "hMerge"):
                NrxCellPrReaderBase.read_h_merge(xml_reader, cellPr)
            elif tag in ("vmerge", "vMerge"):
                vmerge = xml_reader.read_val()

                if vmerge is None:
                    vmerge = "continue"

                cellPr.set_attr(VerticalMerge, xml_to_cell_merge(vmerge))
            elif tag == "tcBorders":
                NrxCellPrReaderBase.read_borders(reader, cellPr, reader.compliance_info)
            elif tag in ("left", "right", "top", "bottom"):
                # WORDSNET-26675 Cell borders without surrounding tcBorders element.
                cellPr.set_attr(border_name_to_cell_attr(tag), xml_reader.read_border())
            elif tag == "shd":
                cellPr.set_attr(Shading, xml_reader.read_shading())
            elif tag == "noWrap":
                cellPr.set_attr(WrapText, not xml_reader.read_bool_val())
            elif tag == "hideMark":
                cellPr.set_attr(HideMark, xml_reader.read_bool_val())
            elif tag == "tcMar":
                NrxCellPrReaderBase.read_margins(xml_reader, cellPr, reader.compliance_info)
            elif tag in ("textFlow", "textDirection"):
                cellPr.set_attr(
                    Orientation,
                    xml_to_text_orientation(xml_reader.read_val(), reader.compliance_info),
                )
            elif tag == "tcFitText":
                cellPr.set_attr(FitText, xml_reader.read_bool_val())
            elif tag == "vAlign":
                cellPr.set_attr(
                    VerticalAlignment,
                    xml_to_cell_vertical_alignment(xml_reader.read_val()),
                )
            elif tag == "p":
                # WORDSNET-14871 Implement reading of the paragraph element from
                # table cell properties level.
                self.__para_reader.read(reader)
            elif tag == "tblHeader":
                # WORDSNET-19201 Implement reading of the 'tblHeader' element from
                # table cell properties level.
                reader.GlobalRowPr.set_attr(HeadingFormat, xml_reader.read_bool_val())
            elif tag == "tcPr":
                # WORDSNET-22773 Implemented reading of a nested 'tcPr' element from a parent 'tcPr'.
                self.read(reader, cellPr)
            else:
                if not self.read_format_specific(tag, reader, cellPr):
                    xml_reader.ignore_element()

        # WORDSNET-14978 Allow preferred width for first cell in merge only and ignore rest.
        if cellPr.horizontal_merge == CellMerge.Previous:
            cellPr.remove(PreferredWidth)

    @staticmethod
    def read_borders(reader: NrxDocumentReaderBase, cellPr: CellPr, cInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_cell_borders(reader, cellPr, cInfo) is not _fast_paths.DECLINED:
                return
        NrxCellPrReaderBase._read_cell_borders_port(reader, cellPr, cInfo)

    @staticmethod
    def _read_cell_borders_port(reader: NrxDocumentReaderBase, cellPr: CellPr, cInfo: OoxmlComplianceInfo) -> None:
        xml_reader = reader.xml_reader

        while xml_reader.read_child("tcBorders"):
            # The name is cached before the border is read, as the order of evaluation requires.
            border_name = xml_reader.local_name
            if border_name in ("top", "bottom", "left", "right", "tl2br", "tr2bl", "insideH", "insideV"):
                cellPr.set_attr(border_name_to_cell_attr(border_name), xml_reader.read_border())
            elif border_name in ("start", "end"):  # iso29500
                cInfo.mark_as_iso_transitional()
                cellPr.set_attr(border_name_to_cell_attr(border_name), xml_reader.read_border())
            else:
                xml_reader.ignore_element()

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, cellPr: CellPr) -> bool:
        raise NotImplementedError

    @staticmethod
    def read_h_merge(xmlReader: NrxXmlReader, cellPr: CellPr) -> None:
        hmerge = xmlReader.read_val()

        if hmerge is None:
            hmerge = "continue"

        cellPr.set_attr(HorizontalMerge, xml_to_cell_merge(hmerge))

    @staticmethod
    def read_h_merge_only(xmlReader: NrxXmlReader, cellPr: CellPr) -> None:
        tag_name = xmlReader.local_name
        while xmlReader.read_child(tag_name):
            if xmlReader.local_name in ("hmerge", "hMerge"):  # WML
                NrxCellPrReaderBase.read_h_merge(xmlReader, cellPr)
            else:
                xmlReader.ignore_element_no_warn()

    @staticmethod
    def read_margins(xmlReader: NrxXmlReader, cellPr: CellPr, cInfo: OoxmlComplianceInfo) -> None:
        if _fast_paths.ENABLED:
            if _fast_props.read_cell_margins(xmlReader, cellPr, cInfo) is not _fast_paths.DECLINED:
                return
        NrxCellPrReaderBase._read_cell_margins_port(xmlReader, cellPr, cInfo)

    @staticmethod
    def _read_cell_margins_port(xmlReader: NrxXmlReader, cellPr: CellPr, cInfo: OoxmlComplianceInfo) -> None:
        while xmlReader.read_child("tcMar"):
            tag = xmlReader.local_name
            if tag == "top":
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, TopPadding, cInfo)
            elif tag == "left":
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, LeftPadding, cInfo)
            elif tag == "start":  # iso29500
                cInfo.mark_as_iso_transitional()
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, LeftPadding, cInfo)
            elif tag == "bottom":
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, BottomPadding, cInfo)
            elif tag == "right":
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, RightPadding, cInfo)
            elif tag == "end":  # iso29500
                cInfo.mark_as_iso_transitional()
                NrxCellPrReaderBase.set_attr_margin(xmlReader, cellPr, RightPadding, cInfo)
            else:
                xmlReader.ignore_element()

    @staticmethod
    def set_attr_margin(xmlReader: NrxXmlReader, cellPr: CellPr, atrKey: int, cInfo: OoxmlComplianceInfo) -> None:
        width = xmlReader.read_length(cInfo)

        # WORDSNET-13442 In case when type of unit measure is "nil" and value does not contain additional info about
        # measure unit such length elements are skipped (same behavior as MSW).
        if width.type_orig != 0:
            cellPr.set_attr(atrKey, width.value_raw)