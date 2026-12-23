from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlpiechart import DmlPieChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
else:
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')


class DmlPie3DChart(DmlPieChart):
    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.Pie3DChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Pie3D