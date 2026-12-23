from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlpiechart import DmlPieChart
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


class DmlDoughnutChart(DmlPieChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.DoughnutChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Doughnut

    @property
    def hole_size(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.HoleSize))

    @hole_size.setter
    def hole_size(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.HoleSize, value)