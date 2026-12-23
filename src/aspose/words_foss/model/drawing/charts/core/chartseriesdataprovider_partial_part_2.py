from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
else:
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')


class ChartSeriesDataProvider_partial_part_2:
    def bubble_size_to_dml_chart_value(self, value: float, index: int) -> DmlChartValue:
        return (
            DmlChartNumValue(index, value, self.bubble_size_dml_chart_values.format_code)
            if not self.is_null_bubble_size(value)
            else None
        )

    @staticmethod
    def is_null_bubble_size(value: float) -> bool:
        return math.isnan(value)