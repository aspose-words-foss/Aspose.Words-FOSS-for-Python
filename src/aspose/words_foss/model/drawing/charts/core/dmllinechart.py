from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars import DmlChartUpDownBars
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


class DmlLineChart(DmlCartesianPlaneChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.LineChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        grouping = self.chart_pr.grouping
        if grouping == Grouping.Stacked:
            return ChartSeriesType.LineStacked
        if grouping == Grouping.PercentStacked:
            return ChartSeriesType.LinePercentStacked
        return ChartSeriesType.Line

    @property
    def drop_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.DropLines)

    @property
    def grouping(self) -> Grouping:
        return self.chart_pr.grouping

    @grouping.setter
    def grouping(self, value: Grouping) -> None:
        self.chart_pr.grouping = value

    @property
    def hi_low_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.HiLowLines)

    @property
    def is_drop_lines_visible(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.IsDropLinesVisible))

    @property
    def is_hi_low_lines_visible(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.IsHiLowLinesVisible))

    @property
    def show_marker(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.ShowMarker))

    @show_marker.setter
    def show_marker(self, value: bool) -> None:
        self.chart_pr.set_property(DmlChartAttrs.ShowMarker, value)

    @property
    def smooth(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.Smooth))

    @smooth.setter
    def smooth(self, value: bool) -> None:
        self.chart_pr.set_property(DmlChartAttrs.Smooth, value)

    @property
    def up_down_bars(self) -> DmlChartUpDownBars:
        return self.chart_pr.get_property(DmlChartAttrs.UpDownBars)