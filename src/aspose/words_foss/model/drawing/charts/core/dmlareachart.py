from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


class DmlAreaChart(DmlCartesianPlaneChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.AreaChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        grouping = self.chart_pr.grouping
        if grouping == Grouping.Stacked:
            return ChartSeriesType.AreaStacked
        if grouping == Grouping.PercentStacked:
            return ChartSeriesType.AreaPercentStacked
        return ChartSeriesType.Area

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
    def is_drop_lines_visible(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.IsDropLinesVisible))