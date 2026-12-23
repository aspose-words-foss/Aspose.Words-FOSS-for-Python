from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlbarchart import DmlBarChart
from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


class DmlBar3DChart(DmlBarChart, IDmlChart3D):
    @property
    def ax_id_z(self) -> int:
        value = self.chart_pr.get_property(DmlChartAttrs.AxIdZ)
        return int(value) if value is not None else -1

    @property
    def ax_z(self) -> ChartAxis:
        return self.plot_area.get_axis(self.ax_id_z)

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.Bar3DChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        bar_direction = self.chart_pr.bar_direction
        if bar_direction == BarDirection.Bar:
            grouping = self.chart_pr.grouping
            if grouping == Grouping.Stacked:
                return ChartSeriesType.Bar3DStacked
            if grouping == Grouping.PercentStacked:
                return ChartSeriesType.Bar3DPercentStacked
            return ChartSeriesType.Bar3D
        if bar_direction == BarDirection.Column:
            grouping = self.chart_pr.grouping
            if grouping == Grouping.Stacked:
                return ChartSeriesType.Column3DStacked
            if grouping == Grouping.PercentStacked:
                return ChartSeriesType.Column3DPercentStacked
            if grouping == Grouping.Clustered:
                return ChartSeriesType.Column3DClustered
            return ChartSeriesType.Column3D
        raise InvalidOperationException()

    @property
    def gap_depth(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.GapDepth))

    @gap_depth.setter
    def gap_depth(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.GapDepth, value)

    @property
    def shape(self) -> Shape:
        return self.chart_pr.get_property(DmlChartAttrs.Shape)

    @shape.setter
    def shape(self, value: Shape) -> None:
        self.chart_pr.set_property(DmlChartAttrs.Shape, value)