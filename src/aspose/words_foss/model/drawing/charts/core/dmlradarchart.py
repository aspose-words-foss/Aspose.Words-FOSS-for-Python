from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle import RadarStyle
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    RadarStyle = _lazy_import(globals(), 'RadarStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle', 'RadarStyle')


class DmlRadarChart(DmlCartesianPlaneChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.RadarChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Radar

    @property
    def radar_style(self) -> RadarStyle:
        return RadarStyle(self.chart_pr.get_property(DmlChartAttrs.RadarStyle))

    @radar_style.setter
    def radar_style(self, value: RadarStyle) -> None:
        self.chart_pr.set_property(DmlChartAttrs.RadarStyle, value)