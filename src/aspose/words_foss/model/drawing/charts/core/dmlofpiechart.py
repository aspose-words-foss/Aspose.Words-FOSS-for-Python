from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.dmlpiechart import DmlPieChart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype import OfPieType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.splittype import SplitType
else:
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    OfPieType = _lazy_import(globals(), 'OfPieType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype', 'OfPieType')


class DmlOfPieChart(DmlPieChart):

    @property
    def chart_type(self) -> DmlChartType:
        return DmlChartType.OfPieChart

    @property
    def cust_split(self) -> list[int]:
        return self.chart_pr.get_property(DmlChartAttrs.CustSplit)

    @cust_split.setter
    def cust_split(self, value: list[int]) -> None:
        self.chart_pr.set_property(DmlChartAttrs.CustSplit, value)

    @property
    def default_series_type(self) -> ChartSeriesType:
        if self.chart_pr.of_pie_type == OfPieType.Bar:
            return ChartSeriesType.PieOfBar
        return ChartSeriesType.PieOfPie

    @property
    def gap_width(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.GapWidth))

    @gap_width.setter
    def gap_width(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.GapWidth, value)

    @property
    def of_pie_type(self) -> OfPieType:
        return self.chart_pr.of_pie_type

    @of_pie_type.setter
    def of_pie_type(self, value: OfPieType) -> None:
        self.chart_pr.of_pie_type = value

    @property
    def second_pie_size(self) -> int:
        return int(self.chart_pr.get_property(DmlChartAttrs.SecondPieSize))

    @second_pie_size.setter
    def second_pie_size(self, value: int) -> None:
        self.chart_pr.set_property(DmlChartAttrs.SecondPieSize, value)

    @property
    def ser_lines(self) -> DmlChartSpPr:
        return self.chart_pr.get_property(DmlChartAttrs.SerLines)

    @property
    def split_pos(self) -> float:
        return float(self.chart_pr.get_property(DmlChartAttrs.SplitPos))

    @split_pos.setter
    def split_pos(self, value: float) -> None:
        self.chart_pr.set_property(DmlChartAttrs.SplitPos, value)

    @property
    def split_type(self) -> SplitType:
        return self.chart_pr.get_property(DmlChartAttrs.SplitType)

    @split_type.setter
    def split_type(self, value: SplitType) -> None:
        self.chart_pr.set_property(DmlChartAttrs.SplitType, value)