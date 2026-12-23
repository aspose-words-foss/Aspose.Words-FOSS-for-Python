from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformat import DmlChartBandFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DmlChartBandFormat = _lazy_import(globals(), 'DmlChartBandFormat', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformat', 'DmlChartBandFormat')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')


class DmlChartBandFormats:
    def __init__(self) -> None:
        self.__fmts: IntToObjDictionary[DmlChartBandFormat] = IntToObjDictionary()

    def add_fmt(self, index: int, spPr: DmlChartSpPr) -> None:
        self.__fmts[index] = DmlChartBandFormat(index, spPr)

    def clone(self) -> DmlChartBandFormats:
        lhs = DmlChartBandFormats()

        enumerator = self.__fmts.get_enumerator()
        while enumerator.move_next():
            format = enumerator.current_value
            lhs.__fmts[enumerator.current_key] = format.clone()

        return lhs

    @property
    def count(self) -> int:
        return self.__fmts.count

    @property
    def formats(self) -> list[DmlChartBandFormat]:
        return self.__fmts.values

    def get_fmt(self, index: int) -> DmlChartSpPr:
        try:
            pr = self.__fmts[index]
        except KeyError:
            pr = None
        return pr.sp_pr if pr is not None else DmlChartSpPr()