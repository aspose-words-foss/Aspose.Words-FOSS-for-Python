from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartDummyValue(DmlChartValue):
    @overload
    def __init__(self, index: int, value: float, /) -> None: ...
    @overload
    def __init__(self, index: int, value: float, isVisible: bool, /) -> None: ...
    def __init__(self, index: int, value: float, isVisible: bool = ..., /) -> None:
        if isVisible is ...:
            isVisible = True
        super().__init__(index, DmlChartValueType.None_)
        self.__value = value
        self.__is_visible = isVisible

    @property
    def is_visible(self) -> bool:
        return self.__is_visible

    @property
    def string_value(self) -> str:
        return ""

    @property
    def value(self) -> float:
        return self.__value