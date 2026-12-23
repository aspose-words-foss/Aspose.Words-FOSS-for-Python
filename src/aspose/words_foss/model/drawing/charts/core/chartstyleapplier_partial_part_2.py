from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.charts.legendposition import LegendPosition
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    LegendPosition = _lazy_import(globals(), 'LegendPosition', 'aspose.words_foss.model.drawing.charts.legendposition', 'LegendPosition')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')


class ChartStyleApplier_partial_part_2:
    def define_black_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            grouping = chart.chart_pr.grouping
            if grouping == Grouping.Stacked or grouping == Grouping.PercentStacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            elif bar_chart.bar_dir == BarDirection.Bar:
                bar_chart.gap_width = 115
                bar_chart.overlap = -20
            else:
                bar_chart.gap_width = 100
                bar_chart.overlap = -24
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type == ChartSeriesType.Treemap or series_type == ChartSeriesType.Sunburst:
                self.legend.set_position_internal(LegendPosition.Bottom)
            elif series_type == ChartSeriesType.BoxAndWhisker:
                self.legend.set_position_internal(LegendPosition.Bottom)
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.5)
                for index in range(chart.series.count):
                    series = chart.series[index]
                    series.layout_pr.is_mean_line_visible = True
            elif series_type == ChartSeriesType.Waterfall:
                from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
                ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.InsideEnd)
            elif series_type == ChartSeriesType.Funnel:
                if self.chart_format.legend is None:
                    self.legend.set_position_internal(LegendPosition.Top)
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

    def define_flat_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        series_type = chart.series[0].series_type if chart.series.count > 0 else -1
        if (not chart.is_3_d
                and chart.chart_type != DmlChartType.BubbleChart
                and series_type != ChartSeriesType.Histogram
                and series_type != ChartSeriesType.Pareto):
            self.legend.set_position_internal(LegendPosition.Top)
        grouping = chart.chart_pr.grouping
        is_stacked = grouping == Grouping.Stacked or grouping == Grouping.PercentStacked
        if chart.has_axis:
            chart.axis_y.has_minor_gridlines = True
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            if is_stacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 269 if bar_chart.bar_dir == BarDirection.Bar else 199
                bar_chart.overlap = 0
        elif chart_type == DmlChartType.ChartExChart:
            if series_type == ChartSeriesType.BoxAndWhisker:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.5)
            elif series_type == ChartSeriesType.Waterfall:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.03)

    def define_gradient_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        grouping = chart.chart_pr.grouping
        is_stacked = grouping == Grouping.Stacked or grouping == Grouping.PercentStacked
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            is_bar = bar_chart.bar_dir == BarDirection.Bar
            if is_stacked:
                bar_chart.gap_width = 225
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 326 if is_bar else 355
                bar_chart.overlap = -58 if is_bar else -70
        elif chart_type == DmlChartType.Bar3DChart:
            bar_3d_chart = chart
            if bar_3d_chart.bar_dir == BarDirection.Column or is_stacked:
                bar_3d_chart.gap_width = 225
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type == ChartSeriesType.BoxAndWhisker:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.75)
            elif series_type == ChartSeriesType.Waterfall:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.5)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.5)

    def define_muted_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            is_bar = bar_chart.bar_dir == BarDirection.Bar
            grouping = chart.chart_pr.grouping
            if grouping == Grouping.Stacked or grouping == Grouping.PercentStacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 100
                bar_chart.overlap = 0 if is_bar else -24
        elif chart_type == DmlChartType.LineChart:
            chart.chart_pr.set_property(DmlChartAttrs.IsDropLinesVisible, True)
        elif chart_type == DmlChartType.RadarChart:
            self.legend.set_position_internal(LegendPosition.Bottom)
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type == ChartSeriesType.Treemap or series_type == ChartSeriesType.Sunburst:
                self.legend.set_position_internal(LegendPosition.Bottom)
            elif series_type == ChartSeriesType.BoxAndWhisker:
                self.legend.set_position_internal(LegendPosition.Bottom)
                for index in range(chart.series.count):
                    series = chart.series[index]
                    series.layout_pr.is_mean_line_visible = True
            elif series_type == ChartSeriesType.Waterfall:
                self.legend.set_position_internal(LegendPosition.Bottom)
                from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier
                ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.InsideEnd)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

    def define_saturated_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        # The styles look similar, but with slight differences.
        if chart.chart_type != DmlChartType.LineChart:
            self.define_muted_style_dependent_properties(chart)

    def define_shaded_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        series_type = chart.series[0].series_type if chart.series.count > 0 else -1
        if (chart.chart_type != DmlChartType.BubbleChart
                and series_type != ChartSeriesType.Histogram
                and series_type != ChartSeriesType.Pareto
                and series_type != ChartSeriesType.Funnel):
            self.legend.set_position_internal(LegendPosition.Top)
        grouping = chart.chart_pr.grouping
        is_stacked = grouping == Grouping.Stacked or grouping == Grouping.PercentStacked
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            is_bar = bar_chart.bar_dir == BarDirection.Bar
            if is_stacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 227 if is_bar else 164
                bar_chart.overlap = -48 if is_bar else -22
        elif chart_type == DmlChartType.Bar3DChart:
            bar_chart = chart
            bar_chart.gap_width = 150 if is_stacked else 160
            if not is_stacked:
                bar_chart.chart_pr.set_property(DmlChartAttrs.GapDepth, 0)
                self.chart_format.view_3_d.rot_x = 10
                self.chart_format.view_3_d.rot_y = 0
                self.chart_format.view_3_d.r_ang_ax = False
        elif chart_type == DmlChartType.DoughnutChart:
            doughnut_chart = chart
            doughnut_chart.hole_size = 70
        elif chart_type == DmlChartType.ChartExChart:
            if series_type == ChartSeriesType.BoxAndWhisker:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.1)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.2)

    def define_shadowed_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart:
            bar_chart = chart
            is_bar = bar_chart.bar_dir == BarDirection.Bar
            grouping = chart.chart_pr.grouping
            if grouping == Grouping.Stacked or grouping == Grouping.PercentStacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 115 if is_bar else 100
                bar_chart.overlap = -20 if is_bar else -24
        elif chart_type == DmlChartType.RadarChart:
            self.legend.set_position_internal(LegendPosition.Top)
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type == ChartSeriesType.BoxAndWhisker:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.0)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

    def define_style_dependent_properties(self, chart: DmlChart) -> None:
        style = self.style
        if style == ChartStyle.Normal:
            # No changes.
            pass
        elif style == ChartStyle.Muted:
            self.define_muted_style_dependent_properties(chart)
        elif style == ChartStyle.Saturated:
            self.define_saturated_style_dependent_properties(chart)
        elif style == ChartStyle.Shaded:
            self.define_shaded_style_dependent_properties(chart)
        elif style == ChartStyle.Flat:
            self.define_flat_style_dependent_properties(chart)
        elif style == ChartStyle.Shadowed:
            self.define_shadowed_style_dependent_properties(chart)
        elif style == ChartStyle.Gradient:
            self.define_gradient_style_dependent_properties(chart)
        elif style == ChartStyle.Original:
            self.define_original_style_dependent_properties(chart)
        elif style == ChartStyle.Transparent1:
            self.define_transparent_1_style_dependent_properties(chart)
        elif style == ChartStyle.Transparent2:
            self.define_transparent_2_style_dependent_properties(chart)
        elif style == ChartStyle.Outline:
            self.define_outline_style_dependent_properties(chart)
        elif style == ChartStyle.OutlineBlack:
            self.define_outline_black_style_dependent_properties(chart)
        elif style == ChartStyle.Black:
            self.define_black_style_dependent_properties(chart)
        elif style == ChartStyle.Grey:
            self.define_grey_style_dependent_properties(chart)
        elif style == ChartStyle.Blue:
            self.define_blue_style_dependent_properties(chart)
        elif style == ChartStyle.ShadedPlot:
            self.define_shaded_plot_style_dependent_properties(chart)
        else:
            raise InvalidOperationException("Unknown chart style.")

    def define_transparent_1_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        grouping = chart.chart_pr.grouping
        is_stacked = grouping == Grouping.Stacked or grouping == Grouping.PercentStacked
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart or chart_type == DmlChartType.Bar3DChart:
            bar_chart = chart
            is_bar = bar_chart.bar_dir == BarDirection.Bar
            if is_stacked:
                bar_chart.gap_width = 80
                bar_chart.overlap = 100
            elif chart_type == DmlChartType.BarChart:
                bar_chart.gap_width = 90 if is_bar else 80
                bar_chart.overlap = 10 if is_bar else 25
            else:
                bar_chart.gap_width = 150
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type == ChartSeriesType.BoxAndWhisker:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.25)
            elif series_type == ChartSeriesType.Waterfall:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.25)
            elif series_type == ChartSeriesType.Funnel:
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.15)

    def define_transparent_2_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100
        grouping = chart.chart_pr.grouping
        is_stacked = grouping == Grouping.Stacked or grouping == Grouping.PercentStacked
        chart_type = chart.chart_type
        if chart_type == DmlChartType.BarChart or chart_type == DmlChartType.Bar3DChart:
            bar_chart = chart
            if is_stacked:
                bar_chart.gap_width = 100
                bar_chart.overlap = 100
            elif chart_type == DmlChartType.BarChart:
                bar_chart.gap_width = 100
                bar_chart.overlap = 0
            else:
                bar_chart.gap_width = 150
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count == 0:
                return
            series_type = chart.series[0].series_type
            if series_type in (ChartSeriesType.BoxAndWhisker,
                               ChartSeriesType.Waterfall,
                               ChartSeriesType.Funnel):
                chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

    def mark_markers_for_showing_if_required(self, series: ChartSeries) -> None:
        chart_type = series.chart.chart_type
        if chart_type != DmlChartType.LineChart and chart_type != DmlChartType.RadarChart:
            return
        style = self.style
        if style == ChartStyle.Original or style == ChartStyle.Grey or style == ChartStyle.Blue:
            if chart_type == DmlChartType.LineChart or (
                    chart_type == DmlChartType.RadarChart and style == ChartStyle.Blue):
                series.default_data_point.marker.set_symbol_internal(MarkerSymbol.Default)