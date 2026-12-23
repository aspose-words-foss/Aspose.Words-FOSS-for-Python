from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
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


class DmlBarChart(DmlCartesianPlaneChart):
    @property
    def bar_dir(self) -> BarDirection:
        return BarDirection(self.chart_pr.get_property(DmlChartAttrs.BarDir))

    @bar_dir.setter
    def bar_dir(self, value: BarDirection) -> None:
        self.chart_pr.set_property(DmlChartAttrs.BarDir, value)

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.BarChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        bar_direction = self.chart_pr.bar_direction
        if bar_direction == BarDirection.Bar:
            grouping = self.chart_pr.grouping
            if grouping == Grouping.Stacked:
                return ChartSeriesType.BarStacked
            if grouping == Grouping.PercentStacked:
                return ChartSeriesType.BarPercentStacked
            return ChartSeriesType.Bar
        if bar_direction == BarDirection.Column:
            grouping = self.chart_pr.grouping
            if grouping == Grouping.Stacked:
                return ChartSeriesType.ColumnStacked
            if grouping == Grouping.PercentStacked:
                return ChartSeriesType.ColumnPercentStacked
            return ChartSeriesType.Column
        raise InvalidOperationException("Unknown bar or column chart.")

    @property
    def gap_width(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.GapWidth))

    @gap_width.setter
    def gap_width(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.GapWidth, value)

    @property
    def grouping(self) -> Grouping:
        return self.chart_pr.grouping

    @grouping.setter
    def grouping(self, value: Grouping) -> None:
        self.chart_pr.grouping = value

    @property
    def overlap(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.Overlap))

    @overlap.setter
    def overlap(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.Overlap, value)

    @property
    def ser_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.SerLines)