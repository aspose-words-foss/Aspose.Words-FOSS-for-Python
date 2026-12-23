from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle import ScatterStyle
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ScatterStyle = _lazy_import(globals(), 'ScatterStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.scatterstyle', 'ScatterStyle')


class DmlScatterChart(DmlCartesianPlaneChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.ScatterChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Scatter

    @property
    def scatter_style(self) -> ScatterStyle:
        return ScatterStyle(self.chart_pr.get_property(DmlChartAttrs.ScatterStyle))

    @scatter_style.setter
    def scatter_style(self, value: ScatterStyle) -> None:
        self.chart_pr.set_property(DmlChartAttrs.ScatterStyle, value)

    @property
    def show_line(self) -> bool:
        style = self.scatter_style
        if style in (ScatterStyle.Marker, ScatterStyle.None_):
            return False
        return True

    @property
    def show_marker(self) -> bool:
        style = self.scatter_style
        if style in (ScatterStyle.Marker, ScatterStyle.LineMarker, ScatterStyle.SmoothMarker):
            return True
        return False

    @property
    def smooth(self) -> bool:
        style = self.scatter_style
        if style in (ScatterStyle.SmoothMarker, ScatterStyle.Smooth):
            return True
        return False