from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlbarchart import DmlBarChart
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmldoughnutchart import DmlDoughnutChart
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic import DoubleOrAutomatic
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.charts.legendposition import LegendPosition
else:
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DoubleOrAutomatic = _lazy_import(globals(), 'DoubleOrAutomatic', 'aspose.words_foss.model.drawing.charts.core.simpletypes.doubleorautomatic', 'DoubleOrAutomatic')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    LegendPosition = _lazy_import(globals(), 'LegendPosition', 'aspose.words_foss.model.drawing.charts.legendposition', 'LegendPosition')


class ChartStyleApplier_partial_part_1:
    def define_blue_style_dependent_properties(self, chart: DmlChart) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        chart_type = chart.chart_type
        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        if chart_type == DmlChartType.Area3DChart:
            if not is_stacked:
                self.legend.set_position_internal(LegendPosition.None_)
        elif chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            bar_chart: DmlBarChart = chart
            if chart.is_3_d and (grouping == Grouping.Standard):
                self.legend.set_position_internal(LegendPosition.None_)

            if is_stacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 70
                if chart_type == DmlChartType.BarChart:
                    bar_chart.overlap = -20
        elif chart_type == DmlChartType.BubbleChart:
            ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.Center)
            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_bubble_size = False
        elif chart_type == DmlChartType.Line3DChart:
            self.legend.set_position_internal(LegendPosition.None_)
        elif chart_type in (
            DmlChartType.DoughnutChart,
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
        ):
            if chart_type == DmlChartType.DoughnutChart:
                ChartStyleApplier.show_data_labels(chart)
                doughnut_chart: DmlDoughnutChart = chart
                doughnut_chart.hole_size = 50
            else:
                ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.InsideEnd)

            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_value = False
                series.data_labels.show_percentage = True
                series.data_labels.show_category_name = True
                series.data_labels.show_leader_lines = True
                series.data_labels.separator = "\r"
                series.data_labels.label_pr.set_property(
                    DmlChartDataLabelAttrs.LeaderLines, DmlChartSpPr()
                )

            self.legend.set_position_internal(LegendPosition.None_)
        elif chart_type == DmlChartType.StockChart:
            if chart.has_axis:
                chart.axis_y.has_major_gridlines = False
                chart.axis_y.has_minor_gridlines = False
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type in (ChartSeriesType.Treemap, ChartSeriesType.Sunburst):
                    self.legend.set_position_internal(LegendPosition.None_)
                elif series_type == ChartSeriesType.Funnel:
                    self.legend.set_position_internal(LegendPosition.Top)
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

                    for i in range(chart.series.count):
                        series = chart.series[i]
                        series.set_has_data_labels(False)

    def define_grey_style_dependent_properties(self, chart: DmlChart) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        if chart.has_axis:
            chart.axis_x.has_major_gridlines = False
            chart.axis_y.has_major_gridlines = (chart.chart_type != DmlChartType.BubbleChart)
            chart.axis_y.has_minor_gridlines = False

        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        chart_type = chart.chart_type
        if chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            bar_chart: DmlBarChart = chart
            if not chart.is_3_d:
                ChartStyleApplier.show_data_labels(
                    chart,
                    ChartDataLabelPosition.Center if is_stacked else ChartDataLabelPosition.InsideEnd,
                )

            if (not chart.is_3_d) or is_stacked:
                for i in range(chart.series.count):
                    series = chart.series[i]
                    leader_lines = DmlChartSpPr()
                    series.data_labels.label_pr.set_extension_property(
                        DmlChartDataLabelAttrs.LeaderLines, leader_lines
                    )
                    series.data_labels.label_pr.set_extension_property(
                        DmlChartDataLabelAttrs.ShowLeaderLines, True
                    )

                if (bar_chart.bar_dir == BarDirection.Column) or is_stacked:
                    chart.axis_y.set_hidden_internal(True)
            else:
                self.chart_format.view_3_d.rot_x = 0
                self.chart_format.view_3_d.rot_y = 0
                self.chart_format.view_3_d.r_ang_ax = False
                self.chart_format.view_3_d.depth_percent = 60
                self.chart_format.view_3_d.perspective = 100

            if is_stacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                bar_chart.gap_width = 65
                if chart_type == DmlChartType.BarChart:
                    bar_chart.overlap = 0
        elif chart_type == DmlChartType.BubbleChart:
            ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.Center)
            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_bubble_size = False
        elif chart_type == DmlChartType.LineChart:
            ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.Center)
            chart.axis_y.set_hidden_internal(True)
        elif chart_type in (
            DmlChartType.DoughnutChart,
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
        ):
            if chart_type == DmlChartType.DoughnutChart:
                ChartStyleApplier.show_data_labels(chart)
                doughnut_chart: DmlDoughnutChart = chart
                doughnut_chart.hole_size = 50
            else:
                ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.Center)

            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_value = False
                series.data_labels.show_percentage = True
                series.data_labels.show_leader_lines = True
                series.data_labels.label_pr.set_property(
                    DmlChartDataLabelAttrs.LeaderLines, DmlChartSpPr()
                )

            self.legend.set_position_internal(LegendPosition.Right)

            if chart.is_3_d:
                self.chart_format.view_3_d.rot_x = 50
                self.chart_format.view_3_d.depth_percent = 100
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type in (ChartSeriesType.Treemap, ChartSeriesType.Sunburst):
                    ChartStyleApplier.show_data_labels(chart)
                    self.legend.set_position_internal(LegendPosition.Right)
                elif series_type in (
                    ChartSeriesType.Histogram,
                    ChartSeriesType.Pareto,
                    ChartSeriesType.ParetoLine,
                ):
                    for i in range(chart.series.count):
                        series = chart.series[i]
                        if series.has_data_labels or (
                            series.series_type == ChartSeriesType.ParetoLine
                        ):
                            continue

                        series.set_has_data_labels(True)
                        data_labels = series.data_labels
                        data_labels.show_value = True
                        data_labels.position = ChartDataLabelPosition.InsideEnd

                    chart.axis_y.set_hidden_internal(True)
                elif series_type == ChartSeriesType.BoxAndWhisker:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.5)
                    self.legend.set_position_internal(LegendPosition.Bottom)
                elif series_type == ChartSeriesType.Funnel:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.15)
                elif series_type == ChartSeriesType.Waterfall:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.25)
                    chart.axis_y.set_hidden_internal(True)

    def define_original_style_dependent_properties(self, chart: DmlChart) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        if chart.has_axis:
            chart.axis_x.has_major_gridlines = True
            chart.axis_y.has_major_gridlines = (chart.chart_type == DmlChartType.ScatterChart)
            chart.axis_y.has_minor_gridlines = False

        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        chart_type = chart.chart_type
        if chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            self.legend.set_position_internal(LegendPosition.Top)

            bar_chart: DmlBarChart = chart
            if chart.is_3_d:
                if is_stacked:
                    ChartStyleApplier.show_data_labels(chart)
            else:
                ChartStyleApplier.show_data_labels(
                    chart,
                    ChartDataLabelPosition.Center if is_stacked else ChartDataLabelPosition.OutsideEnd,
                )

            if (not chart.is_3_d) or is_stacked:
                for i in range(chart.series.count):
                    series = chart.series[i]
                    leader_lines = DmlChartSpPr()
                    series.data_labels.label_pr.set_extension_property(
                        DmlChartDataLabelAttrs.LeaderLines, leader_lines
                    )
                    series.data_labels.label_pr.set_extension_property(
                        DmlChartDataLabelAttrs.ShowLeaderLines, True
                    )

                chart.axis_y.set_hidden_internal(True)

            is_bar = (bar_chart.bar_dir == BarDirection.Bar)
            if is_stacked:
                bar_chart.gap_width = 79
                bar_chart.overlap = 100
            else:
                if chart_type == DmlChartType.BarChart:
                    bar_chart.gap_width = 390 if is_bar else 444
                    bar_chart.overlap = -75 if is_bar else -90
                else:
                    bar_chart.gap_width = 285 if is_bar else 300
        elif chart_type == DmlChartType.LineChart:
            self.legend.set_position_internal(LegendPosition.Top)
        elif chart_type in (
            DmlChartType.DoughnutChart,
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
        ):
            self.legend.set_position_internal(LegendPosition.None_)

            if chart_type == DmlChartType.DoughnutChart:
                ChartStyleApplier.show_data_labels(chart)
                doughnut_chart: DmlDoughnutChart = chart
                doughnut_chart.hole_size = 40
            else:
                ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.OutsideEnd)

            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_value = False
                series.data_labels.show_category_name = True
                series.data_labels.show_leader_lines = True
                series.data_labels.label_pr.set_property(
                    DmlChartDataLabelAttrs.LeaderLines, DmlChartSpPr()
                )
        elif chart_type == DmlChartType.RadarChart:
            self.legend.set_position_internal(LegendPosition.Top)
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type in (ChartSeriesType.Treemap, ChartSeriesType.Sunburst):
                    self.legend.set_position_internal(LegendPosition.None_)
                    ChartStyleApplier.show_data_labels(chart)
                elif series_type == ChartSeriesType.BoxAndWhisker:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1)

                    for i in range(chart.series.count):
                        series = chart.series[i]
                        series.layout_pr.is_mean_line_visible = True
                elif series_type == ChartSeriesType.Funnel:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.5)

    def define_outline_black_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        series_type = chart.series[0].series_type if chart.series.count > 0 else -1

        chart_type = chart.chart_type
        if (
            (chart_type != DmlChartType.BubbleChart)
            and (chart_type != DmlChartType.ScatterChart)
            and (series_type != ChartSeriesType.Histogram)
            and (series_type != ChartSeriesType.Pareto)
            and (series_type != ChartSeriesType.Funnel)
        ):
            self.legend.set_position_internal(LegendPosition.Top)

        if chart.has_axis:
            chart.axis_x.has_major_gridlines = not chart.is_3_d
            chart.axis_y.has_major_gridlines = not chart.is_3_d

        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        if chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            bar_chart: DmlBarChart = chart
            is_bar = (bar_chart.bar_dir == BarDirection.Bar)
            if is_stacked:
                bar_chart.gap_width = 190
                bar_chart.overlap = 100
            else:
                if chart_type == DmlChartType.BarChart:
                    bar_chart.gap_width = 182 if is_bar else 315
                    bar_chart.overlap = -50 if is_bar else -40
                else:
                    bar_chart.gap_width = 190
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type == ChartSeriesType.BoxAndWhisker:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1)
                elif series_type == ChartSeriesType.Waterfall:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1)
                elif series_type == ChartSeriesType.Funnel:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.6)

    def define_outline_style_dependent_properties(self, chart: DmlChart) -> None:
        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        series_type = chart.series[0].series_type if chart.series.count > 0 else -1

        chart_type = chart.chart_type
        if (
            (chart_type != DmlChartType.BubbleChart)
            and (series_type != ChartSeriesType.Histogram)
            and (series_type != ChartSeriesType.Pareto)
            and (series_type != ChartSeriesType.Funnel)
        ):
            self.legend.set_position_internal(LegendPosition.Top)

        if chart.has_axis:
            chart.axis_y.has_major_gridlines = False
            chart.axis_y.has_minor_gridlines = False

        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        if chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            bar_chart: DmlBarChart = chart
            is_bar = (bar_chart.bar_dir == BarDirection.Bar)
            if is_stacked:
                bar_chart.gap_width = 180
                bar_chart.overlap = 100
            else:
                if chart_type == DmlChartType.BarChart:
                    bar_chart.gap_width = 227 if is_bar else 164
                    bar_chart.overlap = -48 if is_bar else -35
                else:
                    bar_chart.gap_width = 180
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type == ChartSeriesType.BoxAndWhisker:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.25)
                elif series_type == ChartSeriesType.Waterfall:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(1.25)
                elif series_type == ChartSeriesType.Funnel:
                    chart.axis_x.scaling.gap_width = DoubleOrAutomatic.from_double(0.7)

    def define_shaded_plot_style_dependent_properties(self, chart: DmlChart) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        if chart.is_3_d:
            self.chart_format.view_3_d.depth_percent = 100

        chart_type = chart.chart_type
        grouping = chart.chart_pr.grouping
        is_stacked = (grouping == Grouping.Stacked) or (grouping == Grouping.PercentStacked)

        if chart_type == DmlChartType.Area3DChart:
            if (not is_stacked) and chart.has_axis:
                chart.axis_z.has_major_gridlines = True
                chart.axis_z.has_minor_gridlines = False
        elif chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart):
            if chart.has_axis:
                chart.axis_x.has_major_gridlines = True
                chart.axis_x.has_minor_gridlines = False

            bar_chart: DmlBarChart = chart
            if chart.is_3_d and (grouping == Grouping.Standard):
                self.legend.set_position_internal(LegendPosition.None_)

            is_bar = (bar_chart.bar_dir == BarDirection.Bar)
            if is_stacked:
                bar_chart.gap_width = 150
                bar_chart.overlap = 100
            else:
                if chart_type == DmlChartType.BarChart:
                    bar_chart.gap_width = 247 if is_bar else 267
                    bar_chart.overlap = 0 if is_bar else -43
                else:
                    bar_chart.gap_width = 150
        elif chart_type == DmlChartType.BubbleChart:
            ChartStyleApplier.show_data_labels(chart, ChartDataLabelPosition.Center)
            for i in range(chart.series.count):
                series = chart.series[i]
                series.data_labels.show_bubble_size = False
        elif chart_type in (
            DmlChartType.DoughnutChart,
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
        ):
            if chart_type == DmlChartType.DoughnutChart:
                doughnut_chart: DmlDoughnutChart = chart
                doughnut_chart.hole_size = 70

            self.legend.set_position_internal(LegendPosition.Right)
        elif chart_type == DmlChartType.ChartExChart:
            if chart.series.count != 0:
                series_type = chart.series[0].series_type
                if series_type in (ChartSeriesType.Treemap, ChartSeriesType.Sunburst):
                    self.legend.set_position_internal(LegendPosition.Right)