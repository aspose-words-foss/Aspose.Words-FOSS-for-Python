from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue import DmlChartMultiLvlValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartMultiLvlStrValue(DmlChartMultiLvlValue):

    def __init__(self, index: int) -> None:
        super().__init__(index, DmlChartValueType.MultiLvlString)

    def get_level_text_in_reverse_order(self, levelIndexFromEnd: int) -> str:
        return (self.levels[self.levels_count - levelIndexFromEnd - 1]
                if levelIndexFromEnd < self.levels_count else None)

    def get_level_value(self, levelIndex: int) -> DmlChartValue:
        if levelIndex < 0 or levelIndex >= self.levels_count or self.levels[levelIndex] is None:
            return DmlChartDummyValue(self.index, self.value)
        return DmlChartStrValue(self.index, self.levels[levelIndex])

    @property
    def value(self) -> float:
        return float(self.index + 1)