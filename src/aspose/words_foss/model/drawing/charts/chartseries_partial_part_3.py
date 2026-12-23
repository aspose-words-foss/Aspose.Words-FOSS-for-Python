from __future__ import annotations

from functools import cmp_to_key
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartlegendentry import ChartLegendEntry
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecomparer import DmlChartValueComparer
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
else:
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartValueComparer = _lazy_import(globals(), 'DmlChartValueComparer', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecomparer', 'DmlChartValueComparer')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')


class ChartSeries_partial_part_3:
    def end_reading(self) -> None:
        # WORDSNET-8709 There are series with empty datasource, which caused incorrect axis values calculation.
        # To prevent incorrect values calculating, fill rendering data with dummy values if it is empty.
        if not self.is_chart_ex_chart and not self.x.is_empty:
            self.x.data.add_dummy_data(self.last_non_empty_value_index + 1)

    def get_chart_dimension_data(self) -> DmlChartDimensionData:
        # There is nothing to search if current chart does not have axis.
        src = self._ChartSeries__chart
        src_chart_2d = src if isinstance(src, IDmlChart2D) else None
        if src_chart_2d is None:
            return None

        for chart in src.plot_area.non_empty_charts:
            chart_2d = chart if isinstance(chart, IDmlChart2D) else None
            # Skip charts without axis.
            if chart_2d is None:
                continue

            # skip charts that are rendered on other axis that current chart.
            if chart_2d.ax_x.ax_id != src_chart_2d.ax_x.ax_id:
                continue

            next_chart_values = chart.first_series.x

            # Use X values with the same number of not points as Y values has.
            # WORDSNET-18098 LastNonEmptyValueIndex should be checked too.
            if not next_chart_values.is_empty and (
                next_chart_values.values.last_non_empty_value_index == self.y.values.last_non_empty_value_index
                or next_chart_values.values.value_count == self.y.values.value_count
            ):
                return next_chart_values

        return None

    @overload
    def get_index_in_ordered_x_values_array(self, xValue: DmlChartValue, /) -> int: ...
    @overload
    def get_index_in_ordered_x_values_array(self, index: int, /) -> int: ...
    def get_index_in_ordered_x_values_array(self, xValue: DmlChartValue | int, /) -> int:
        if isinstance(xValue, int):
            x = self.x.get_value(xValue)
            return self.get_index_in_ordered_x_values_array(x)

        if xValue is None:
            return -1

        # If XValues are dates, take the index in the reordered array.
        if self.x.is_date:
            array = self.get_ordered_x_values_array_internal()
            comparer = DmlChartValueComparer()
            low = 0
            high = len(array) - 1
            while low <= high:
                mid = low + ((high - low) >> 1)
                order = comparer.compare(array[mid], xValue)
                if order == 0:
                    return mid
                if order < 0:
                    low = mid + 1
                else:
                    high = mid - 1
            return ~low

        return xValue.index

    def get_ordered_x_values_array_internal(self) -> list[DmlChartValue]:
        if self._ChartSeries__ordered_x_values_array is not None:
            return self._ChartSeries__ordered_x_values_array

        xvalues_array: list[DmlChartValue] = []
        # If X values are not present, generate array of dummy values.
        if self.x_values_inherited.data is None:
            for i in range(self.last_non_empty_value_index + 1):
                xvalues_array.append(DmlChartDummyValue(i, i + 1))
        else:
            for i in range(self.value_count):
                x_val = self.x_values_inherited.get_value(i)
                if DmlChartValue.is_null_or_na_n(x_val):
                    continue
                xvalues_array.append(x_val)

        xvalues_array.sort(key=cmp_to_key(DmlChartValueComparer().compare))
        self._ChartSeries__ordered_x_values_array = xvalues_array
        return self._ChartSeries__ordered_x_values_array

    def get_value_based_on_chart_type(self, y: int, x: int) -> int:
        # WORDSNET-19737 If the chart type is "Scatter", the minimum between the number of x values and
        # the number of y values should be used.
        if self.is_scatter_chart_series and (y > 0) and (x > 0):
            return min(y, x)
        elif y >= 0:
            return y
        else:
            return x

    @overload
    @staticmethod
    def get_value_count(values: DmlChartDimensionData, useNonEmptyValueCount: bool, /) -> int: ...
    @overload
    @staticmethod
    def get_value_count(values: DmlChartDimensionData, /) -> int: ...
    @staticmethod
    def get_value_count(values: DmlChartDimensionData, useNonEmptyValueCount: bool = ..., /) -> int:
        if useNonEmptyValueCount is ...:
            useNonEmptyValueCount = False

        if values.is_empty:
            return -1

        value_count = values.data.non_empty_value_count if useNonEmptyValueCount else values.data.value_count

        return value_count if value_count > 0 else -1

    def get_x_value_by_index(self, index: int) -> DmlChartValue:
        if self.x.is_date and not self.is_scatter_chart_series:
            array = self.ordered_x_values_array
            if index >= len(array):
                return None
            if index < 0:
                raise IndexError("Index was outside the bounds of the array.")
            return array[index]

        return self.x_values_inherited.get_value(index)

    @property
    def has_points(self) -> bool:
        return (
            (self._ChartSeries__y is not None)
            and (not self._ChartSeries__y.is_empty)
            and (self._ChartSeries__y.values.value_count > 0)
        )

    @property
    def last_non_empty_value_index(self) -> int:
        y_index = -1 if self.y.is_empty else self.y.data.last_non_empty_value_index
        x_index = -1 if self.x.is_empty else self.x.data.last_non_empty_value_index
        return self.get_value_based_on_chart_type(y_index, x_index)

    @property
    def legend_entry(self) -> ChartLegendEntry:
        chart_format = self._ChartSeries__chart.plot_area.parent_chart_format
        if chart_format.legend is None:
            chart_format.legend = ChartLegend(chart_format)

        return chart_format.legend.legend_entries.get_series_legend_entry(self)

    @property
    def ordered_x_values_array(self) -> list[DmlChartValue]:
        return self.get_ordered_x_values_array_internal()

    def search_for_proper_x_values_source(self) -> DmlChartDimensionData:
        # WORDSNET-18662 Series of ScatterChart can have non-equal numbers of X and Y values.
        # WORDSNET-24211 For Scatter chart use the values from source. Do not replace them.
        if self.is_scatter_chart_series:
            return self.x

        # If x values of current series is empty try to use x values of the first series.
        src = self._ChartSeries__chart.first_series.x if self.x.is_empty else self.x

        # If number of points in X values does not match number of points in y values,
        # try to find other x values source with the same number of points.
        if not src.is_empty and (src.data.value_count == self.y.data.value_count):
            return src

        first_not_empty_chart_data_source = self.get_chart_dimension_data()

        return first_not_empty_chart_data_source if first_not_empty_chart_data_source is not None else src

    @property
    def value_count(self) -> int:
        # WORDSNET-21034 The radar chart uses only non-empty values for category axis data.
        x_count = self.get_value_count(self.x, self._ChartSeries__chart.is_radar_chart)
        y_count = self.get_value_count(self.y)

        return max(self.get_value_based_on_chart_type(y_count, x_count), 0)

    @property
    def x_values_inherited(self) -> DmlChartDimensionData:
        if self._ChartSeries__inherited_x_val is None:
            self._ChartSeries__inherited_x_val = self.search_for_proper_x_values_source()
        return self._ChartSeries__inherited_x_val