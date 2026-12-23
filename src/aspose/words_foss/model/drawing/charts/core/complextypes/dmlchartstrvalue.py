from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartStrValue(DmlChartValue):
    def __init__(self, index: int, value: str) -> None:
        super().__init__(index, DmlChartValueType.String)
        self.__value: str = value

    @property
    def string_value(self) -> str:
        return self.__value

    @property
    def value(self) -> float:
        return float(self.index + 1)