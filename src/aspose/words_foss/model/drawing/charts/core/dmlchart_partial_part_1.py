from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axisdirection import AxisDirection
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    AxisDirection = _lazy_import(globals(), 'AxisDirection', 'aspose.words_foss.model.drawing.charts.axisdirection', 'AxisDirection')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')


class DmlChart_partial_part_1:
    def add_ax_id(self, axId: int) -> AxisDirection:
        direction = AxisDirection.Unspecified
        index = self._DmlChart__ax_id_index
        if index == 0:
            direction = AxisDirection.Y if self.series_type == ChartSeriesType.Funnel else AxisDirection.X
            self.chart_pr.set_property(DmlChartAttrs.AxIdX, axId)
        elif index == 1:
            self.chart_pr.set_property(DmlChartAttrs.AxIdY, axId)
            direction = AxisDirection.Y
        elif index == 2:
            if self.is_chart_ex:
                if self.series_type == ChartSeriesType.Pareto:
                    direction = AxisDirection.Y
            else:
                self.chart_pr.set_property(DmlChartAttrs.AxIdZ, axId)
                direction = AxisDirection.Z
        else:
            raise ArgumentException("there cannot be more than 3 axis.")
        self._DmlChart__ax_id_index += 1
        return direction

    def clear(self) -> None:
        for series in self.series:
            self.remove_series(series)
        self.series.clear()
        axis_x = self.axis_x
        if (axis_x is not None) and axis_x.is_category and not self.plot_area.has_series_of_x_axis(axis_x):
            # Need to clear the X axis date flag otherwise the axis type may not match inserted data.
            self.set_x_axis_date_category_attribute(False)

    @property
    def is_bar_chart(self) -> bool:
        return self.chart_type in (DmlChartType.BarChart, DmlChartType.Bar3DChart)

    @property
    def is_bubble_chart(self) -> bool:
        return self.chart_type == DmlChartType.BubbleChart

    @property
    def is_chart_ex(self) -> bool:
        return self.chart_type == DmlChartType.ChartExChart

    @property
    def is_empty(self) -> bool:
        return (not self.is_supported) or (
            (len(self.non_empty_series) == 0)
            and (self.series_type != ChartSeriesType.Waterfall)
            and (self.series_type != ChartSeriesType.Funnel)
        )

    @property
    def is_line_chart(self) -> bool:
        return self.chart_type == DmlChartType.LineChart

    @property
    def is_percent_stacked(self) -> bool:
        return self.chart_pr.grouping == Grouping.PercentStacked

    @property
    def is_pie_chart(self) -> bool:
        return self.chart_type in (
            DmlChartType.PieChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
            DmlChartType.DoughnutChart,
        )

    @property
    def is_radar_chart(self) -> bool:
        return self.chart_type == DmlChartType.RadarChart

    @property
    def is_scatter(self) -> bool:
        return self.chart_type in (DmlChartType.ScatterChart, DmlChartType.BubbleChart)

    @property
    def is_stacked(self) -> bool:
        grouping = self.chart_pr.grouping
        return (grouping == Grouping.PercentStacked) or (grouping == Grouping.Stacked)

    @property
    def is_supported(self) -> bool:
        chart_type = self.chart_type
        if chart_type in (
            DmlChartType.LineChart,
            DmlChartType.Line3DChart,
            DmlChartType.BubbleChart,
            DmlChartType.PieChart,
            DmlChartType.DoughnutChart,
            DmlChartType.Pie3DChart,
            DmlChartType.OfPieChart,
            DmlChartType.AreaChart,
            DmlChartType.Area3DChart,
            DmlChartType.BarChart,
            DmlChartType.Bar3DChart,
            DmlChartType.ScatterChart,
            DmlChartType.StockChart,
            DmlChartType.RadarChart,
            DmlChartType.SurfaceChart,
            DmlChartType.Surface3DChart,
        ):
            return True
        if chart_type == DmlChartType.ChartExChart:
            return self.is_supported_chart_ex
        return False

    @property
    def is_supported_chart_ex(self) -> bool:
        return self.series_type in (
            ChartSeriesType.Histogram,
            ChartSeriesType.Waterfall,
            ChartSeriesType.Funnel,
        )

    @property
    def is_surface_3_d_chart(self) -> bool:
        return self.chart_type == DmlChartType.Surface3DChart

    @property
    def is_surface_chart(self) -> bool:
        return self.chart_type == DmlChartType.SurfaceChart

    @property
    def max_points_count(self) -> int:
        if self._DmlChart__max_points_count < 0:
            for series in self.series:
                self._DmlChart__max_points_count = max(
                    self._DmlChart__max_points_count, series.value_count
                )
        return self._DmlChart__max_points_count

    def remove_at(self, index: int) -> None:
        series = self.series[index]
        self.series.remove_at(index)
        self.remove_series(series)

    def remove_series(self, series: 'ChartSeries') -> None:
        self.remove_series_data(series.data_id)
        self.plot_area.remove_series(series)

    def remove_series_data(self, dataId: int) -> None:
        if self.is_chart_ex and (dataId >= 0):
            self.chart_space.data.remove(dataId)

    def set_x_axis_date_category_attribute(self, value: bool) -> None:
        axis_x = self.axis_x
        if (axis_x is not None) and axis_x.is_category:
            axis_x.chart_axis_pr.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, value)

    def set_y_stacked_values(self, series: 'ChartSeries', yValuesStackNegative: list[float], yValuesStackPositive: list[float], maxYValues: list[float]) -> None:
        y_values = series.y
        i = 0
        while i < self.max_points_count:
            value = y_values.data.get_original_value(i)
            is_num_value = (value is not None) and (value.value_type == DmlChartValueType.Numeric)

            # WORDSNET-9080 Check whether value is num value. Dummy value might occur here.
            format_code = value.format_code if is_num_value else None

            current_num_value = (0.0 if math.isnan(value.value) else value.value) if is_num_value else 0.0

            # Use different stacks only for bar chart.
            values_stack = (
                yValuesStackNegative
                if ((current_num_value < 0) and self.is_bar_chart)
                else yValuesStackPositive
            )

            values_stack[i] += current_num_value
            current_value = values_stack[i]
            if self.is_percent_stacked:
                numerator = values_stack[i]
                denominator = maxYValues[i]
                if denominator != 0.0:
                    current_value = numerator / denominator
                elif numerator == 0.0 or math.isnan(numerator):
                    current_value = math.nan
                else:
                    current_value = math.copysign(math.inf, numerator) * math.copysign(1.0, denominator)

            # Method add will reset or add value at the specified index.
            y_values.data.add_value(DmlChartNumValue(i, current_value, format_code))
            i += 1