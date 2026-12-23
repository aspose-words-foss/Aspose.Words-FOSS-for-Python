from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlareachart import DmlAreaChart
from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


class DmlArea3DChart(DmlAreaChart, IDmlChart3D):
    @property
    def ax_id_z(self) -> int:
        value = self.chart_pr.get_property(DmlChartAttrs.AxIdZ)
        return int(value) if value is not None else -1

    @property
    def ax_z(self) -> ChartAxis:
        return self.plot_area.get_axis(self.ax_id_z)

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.Area3DChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        grouping = self.chart_pr.grouping
        if grouping == Grouping.Stacked:
            return ChartSeriesType.Area3DStacked
        if grouping == Grouping.PercentStacked:
            return ChartSeriesType.Area3DPercentStacked
        return ChartSeriesType.Area3D

    @property
    def gap_depth(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.GapDepth))

    @gap_depth.setter
    def gap_depth(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.GapDepth, value)