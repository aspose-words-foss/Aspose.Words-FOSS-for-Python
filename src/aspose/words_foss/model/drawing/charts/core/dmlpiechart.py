from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')


class DmlPieChart(DmlChart):
    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.PieChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Pie

    @property
    def first_slice_ang(self) -> int:
        if self.use_zero_first_slice_ang:
            return 0
        return int(self.chart_pr.get_property(DmlChartAttrs.FirstSliceAng))

    @first_slice_ang.setter
    def first_slice_ang(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.FirstSliceAng, value)

    @property
    def render_legend_for_data_points(self) -> bool:
        return True

    @property
    def use_zero_first_slice_ang(self) -> bool:
        return (self.chart_type == DmlChartType.Pie3DChart) or (
            self.chart_type == DmlChartType.OfPieChart
        )