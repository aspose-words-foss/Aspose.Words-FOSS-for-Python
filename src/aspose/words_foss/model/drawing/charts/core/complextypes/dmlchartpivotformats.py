from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformat import DmlChartPivotFormat
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class DmlChartPivotFormats:
    def __init__(self) -> None:
        self.__fmts: IntToObjDictionary[DmlChartPivotFormat] = IntToObjDictionary()

    def add_fmt(self, pivotFormat: DmlChartPivotFormat) -> None:
        self.__fmts[pivotFormat.index] = pivotFormat

    def clone(self) -> DmlChartPivotFormats:
        lhs = DmlChartPivotFormats()
        for pivot_format in self.__fmts.values:
            lhs.add_fmt(pivot_format.clone())
        return lhs

    @property
    def fmts(self) -> IntToObjDictionary[DmlChartPivotFormat]:
        return self.__fmts

    def get_fmt(self, index: int) -> DmlChartPivotFormat:
        return self.__fmts[index]