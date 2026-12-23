from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader_partial_part_1 import DmlChartComplexTypesReader_partial_part_1
from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader_partial_part_2 import DmlChartComplexTypesReader_partial_part_2
from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader_partial_part_3 import DmlChartComplexTypesReader_partial_part_3
from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader_partial_part_4 import DmlChartComplexTypesReader_partial_part_4
from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader_partial_part_5 import DmlChartComplexTypesReader_partial_part_5
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr import DmlChartBinningAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr import DmlChartBinningPr
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_interval_closed_side
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartBinningAttr = _lazy_import(globals(), 'DmlChartBinningAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningattr', 'DmlChartBinningAttr')
    DmlChartBinningPr = _lazy_import(globals(), 'DmlChartBinningPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbinningpr', 'DmlChartBinningPr')
    dml_to_interval_closed_side = _lazy_import(globals(), 'dml_to_interval_closed_side', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_interval_closed_side')


class DmlChartComplexTypesReader(DmlChartComplexTypesReader_partial_part_1, DmlChartComplexTypesReader_partial_part_2, DmlChartComplexTypesReader_partial_part_3, DmlChartComplexTypesReader_partial_part_4, DmlChartComplexTypesReader_partial_part_5, DmlReaderBase):
    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def read_binning(xmlReader: NrxXmlReader) -> DmlChartBinningPr:
        binning_pr = DmlChartBinningPr()

        # Read attributes
        while xmlReader.move_to_next_attribute():
            local_name = xmlReader.local_name
            if local_name == "intervalClosed":
                binning_pr.set_property(
                    DmlChartBinningAttr.IntervalClosed,
                    dml_to_interval_closed_side(xmlReader.value))
            elif local_name == "underflow":
                DmlChartComplexTypesReader.read_double_or_automatic(
                    xmlReader,
                    binning_pr.get_property(DmlChartBinningAttr.Underflow))
            elif local_name == "overflow":
                DmlChartComplexTypesReader.read_double_or_automatic(
                    xmlReader,
                    binning_pr.get_property(DmlChartBinningAttr.Overflow))
            else:
                DmlReaderBase.warn_unexpected(xmlReader)
        xmlReader.move_to_element()

        # Read children
        while xmlReader.read_child("binning"):
            local_name = xmlReader.local_name
            if local_name == "binSize":
                binning_pr.set_property(DmlChartBinningAttr.BinSize, xmlReader.read_double_attribute(1))
            elif local_name == "binCount":
                binning_pr.set_property(DmlChartBinningAttr.BinCount, xmlReader.read_int_attribute(6))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return binning_pr

    @staticmethod
    def read_double_or_automatic(reader: NrxXmlReader, instance: DoubleOrAutomatic) -> None:
        if reader.value == "auto":
            instance.is_auto = True
        else:
            instance.value = formatterpal.try_parse_double_invariant(reader.value)

    @staticmethod
    def read_subtotals(xmlReader: NrxXmlReader) -> list[int]:
        subtotals: list[int] = []

        # Read children
        while xmlReader.read_child("subtotals"):
            local_name = xmlReader.local_name
            if local_name == "idx":
                subtotals.append(xmlReader.read_int_attribute(0))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return subtotals