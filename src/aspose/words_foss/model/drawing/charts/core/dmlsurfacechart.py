from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformats import DmlChartBandFormats
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')


class DmlSurfaceChart(DmlCartesianPlaneChart, IDmlChart3D):

    @property
    def ax_id_z(self) -> int:
        ax_id_z = self.chart_pr.get_property(DmlChartAttrs.AxIdZ)
        return int(ax_id_z) if ax_id_z is not None else -1

    @property
    def ax_z(self) -> ChartAxis:
        return self.plot_area.get_axis(self.ax_id_z)

    @property
    def band_fmts(self) -> DmlChartBandFormats:
        return self.chart_pr.get_property(DmlChartAttrs.BandFmts)

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.SurfaceChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Surface

    @property
    def wireframe(self) -> bool:
        return self.chart_pr.get_property(DmlChartAttrs.Wireframe)

    @wireframe.setter
    def wireframe(self, value: bool) -> None:
        self.chart_pr.set_property(DmlChartAttrs.Wireframe, value)