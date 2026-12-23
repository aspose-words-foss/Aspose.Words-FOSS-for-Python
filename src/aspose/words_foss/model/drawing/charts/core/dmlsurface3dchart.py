from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlsurfacechart import DmlSurfaceChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')


class DmlSurface3DChart(DmlSurfaceChart):
    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.Surface3DChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Surface3D