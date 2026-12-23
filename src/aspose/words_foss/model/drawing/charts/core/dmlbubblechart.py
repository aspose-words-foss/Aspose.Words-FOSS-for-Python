from __future__ import annotations
import math

from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents import SizeRepresents
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    SizeRepresents = _lazy_import(globals(), 'SizeRepresents', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents', 'SizeRepresents')


class DmlBubbleChart(DmlCartesianPlaneChart):
    def __init__(self) -> None:
        super().__init__()
        self.__bubble_3_d: bool = False
        self.__max_bubble_size: float = math.nan

    @property
    def bubble_3_d(self) -> bool:
        return self.__bubble_3_d

    @bubble_3_d.setter
    def bubble_3_d(self, value: bool) -> None:
        self.__bubble_3_d = value

    @property
    def bubble_scale(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.BubbleScale))

    @bubble_scale.setter
    def bubble_scale(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.BubbleScale, value)

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.BubbleChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Bubble3D if self.bubble_3_d else ChartSeriesType.Bubble

    @property
    def max_bubble_size(self) -> float:
        if math.isnan(self.__max_bubble_size):
            self.recalculate_max_bubble_size()
        return self.__max_bubble_size

    def recalculate_max_bubble_size(self) -> None:
        self.__max_bubble_size = 0.0
        for series in self.series:
            i = 0
            while i < series.value_count:
                s = series.size.get_value(i)
                if not DmlChartValue.is_null_or_na_n(s):
                    value = s.float_value
                    current = self.__max_bubble_size
                    if math.isnan(current) or math.isnan(value):
                        self.__max_bubble_size = math.nan
                    elif value > current:
                        self.__max_bubble_size = value
                i += 1

    @property
    def show_neg_bubbles(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.ShowNegBubbles))

    @show_neg_bubbles.setter
    def show_neg_bubbles(self, value: bool) -> None:
        self.chart_pr.set_property(DmlChartAttrs.ShowNegBubbles, value)

    @property
    def size_represents(self) -> SizeRepresents:
        return SizeRepresents(self.chart_pr.get_property(DmlChartAttrs.SizeRepresents))

    @size_represents.setter
    def size_represents(self, value: SizeRepresents) -> None:
        self.chart_pr.set_property(DmlChartAttrs.SizeRepresents, value)