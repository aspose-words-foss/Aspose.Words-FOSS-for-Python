from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlcartesianplanechart import DmlCartesianPlaneChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars import DmlChartUpDownBars
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
else:
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')


class DmlStockChart(DmlCartesianPlaneChart):
    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.StockChart

    @property
    def default_series_type(self) -> ChartSeriesType:
        return ChartSeriesType.Stock

    @property
    def drop_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.DropLines)

    @property
    def hi_low_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.HiLowLines)

    @property
    def is_drop_lines_visible(self) -> bool:
        return bool(self.chart_pr.get_property(DmlChartAttrs.IsDropLinesVisible))

    @property
    def up_down_bars(self) -> DmlChartUpDownBars:
        return self.chart_pr.get_property(DmlChartAttrs.UpDownBars)