from __future__ import annotations
from typing import Any, overload

from aspose.words_foss.model.drawing.charts.core.chartstyleapplier_partial_part_1 import ChartStyleApplier_partial_part_1
from aspose.words_foss.model.drawing.charts.core.chartstyleapplier_partial_part_2 import ChartStyleApplier_partial_part_2
from aspose.words_foss.model.drawing.charts.core.chartstyleapplier_partial_part_3 import ChartStyleApplier_partial_part_3
from aspose.words_foss.model.drawing.charts.core.chartstyleapplier_partial_part_4 import ChartStyleApplier_partial_part_4
from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.charts.core.chartstyleresolver import get_chart_style
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
else:
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')
    get_chart_style = _lazy_import(globals(), 'get_chart_style', 'aspose.words_foss.model.drawing.charts.core.chartstyleresolver', 'get_chart_style')


class ChartStyleApplier(ChartStyleApplier_partial_part_1, ChartStyleApplier_partial_part_2, ChartStyleApplier_partial_part_3, ChartStyleApplier_partial_part_4):
    __expanded_run_properties: list[DmlRunPropertiesIds] = [
        DmlRunPropertiesIds.FontSize, DmlRunPropertiesIds.Bold, DmlRunPropertiesIds.Italics,
        DmlRunPropertiesIds.Underline, DmlRunPropertiesIds.Strikethrough, DmlRunPropertiesIds.Kerning,
        DmlRunPropertiesIds.Baseline,
    ]
    __marker_auto_symbols: list[Any] = [
        MarkerSymbol.Diamond, MarkerSymbol.Square, MarkerSymbol.Triangle, MarkerSymbol.X, MarkerSymbol.Star,
        MarkerSymbol.Circle, MarkerSymbol.Plus, MarkerSymbol.Dot, MarkerSymbol.Dash,
    ]

    def __init__(self, chartSpace: DmlChartSpace) -> None:
        self.__chart_space: DmlChartSpace = chartSpace

    @property
    def chart_format(self) -> DmlChartFormat:
        return self.__chart_space.chart_format

    def fix_data_label_position(self, dataLabels: ChartDataLabelCollection) -> None:
        series_type = dataLabels.series.series_type
        position = dataLabels.position

        style = self.style
        if style == ChartStyle.Blue:
            if series_type == ChartSeriesType.PieOfBar and (
                position == ChartDataLabelPosition.OutsideEnd
                or position == ChartDataLabelPosition.BestFit
            ):
                dataLabels.position = ChartDataLabelPosition.InsideEnd
        elif style == ChartStyle.Grey:
            if series_type in (ChartSeriesType.Bar, ChartSeriesType.Column):
                if position == ChartDataLabelPosition.OutsideEnd:
                    dataLabels.position = ChartDataLabelPosition.InsideEnd
            elif series_type in (
                ChartSeriesType.Bubble,
                ChartSeriesType.Bubble3D,
                ChartSeriesType.Line,
                ChartSeriesType.LineStacked,
                ChartSeriesType.LinePercentStacked,
            ):
                dataLabels.position = ChartDataLabelPosition.Center
        elif style == ChartStyle.Original:
            if dataLabels.series.is_pie_chart_series and series_type != ChartSeriesType.Doughnut:
                dataLabels.position = ChartDataLabelPosition.OutsideEnd

    @property
    def legend(self) -> ChartLegend:
        if self.chart_format.legend is None:
            self.chart_format.legend = ChartLegend(self.chart_format)

        return self.chart_format.legend

    @overload
    @staticmethod
    def show_data_labels(chart: DmlChart, /) -> None: ...
    @overload
    @staticmethod
    def show_data_labels(chart: DmlChart, position: ChartDataLabelPosition, /) -> None: ...
    @staticmethod
    def show_data_labels(chart: DmlChart, position: ChartDataLabelPosition = ..., /) -> None:
        for series in chart.series:
            if series.has_data_labels:
                continue

            series.set_has_data_labels(True)
            data_labels = series.data_labels
            data_labels.show_value = True
            data_labels.show_legend_key = False
            data_labels.show_category_name = False
            data_labels.show_series_name = False
            data_labels.show_percentage = False
            data_labels.show_leader_lines = False

        chart.data_labels.show_value = True

        if position is not ...:
            for series in chart.series:
                series.data_labels.position = position

    @property
    def style(self) -> ChartStyle:
        return get_chart_style(self.__chart_space.dml_chart_style.int_id)