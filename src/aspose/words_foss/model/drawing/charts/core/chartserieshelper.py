from __future__ import annotations

import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.drawing.charts.core.boxandwhiskerplot import BoxAndWhiskerPlot
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')


class ChartSeriesHelper:
    BoxWhiskerSpecialPointCount: int = 4

    class ItemCountInfo:
        @overload
        def __init__(self, count: int, /) -> None: ...
        @overload
        def __init__(self, count: int, lastUsedIndex: int, /) -> None: ...
        def __init__(self, count: int, lastUsedIndex: int = ..., /) -> None:
            if lastUsedIndex is ...:
                lastUsedIndex = count - 1
            self.__count = count
            self.__last_used_index = lastUsedIndex

        @property
        def count(self) -> int:
            return self.__count

        @count.setter
        def count(self, value: int) -> None:
            self.__count = value

        @property
        def last_used_index(self) -> int:
            return self.__last_used_index

        @last_used_index.setter
        def last_used_index(self, value: int) -> None:
            self.__last_used_index = value

    def __init__(self, series: ChartSeries) -> None:
        self.__series: ChartSeries = series

    def fill_box_and_whisker_plot_label_indexes(self, item: BoxAndWhiskerPlot, categoryFirstLabelIndex: int, indexes: IntList) -> None:
        layout_pr = self.__series.layout_pr

        # Indexes of lower outlier labels.
        if layout_pr.is_outliers_visible:
            self.fill_lower_outlier_label_indexes(item, categoryFirstLabelIndex, indexes)

        # Index of lower whisker/extreme label.
        if mathutil.is_less_or_equal(item.lower_extreme, item.lower_quartile):
            indexes.add(categoryFirstLabelIndex + item.lower_outlier_count)

        # Indexes of non-outlier labels.
        if layout_pr.is_non_outliers_visible:
            self.fill_non_outlier_label_indexes(item, categoryFirstLabelIndex, indexes)

        value_count = len(item.values)

        # Index of upper whisker/extreme label.
        if value_count > 1 and mathutil.is_greater_or_equal(item.upper_extreme, item.upper_quartile):
            indexes.add(categoryFirstLabelIndex + value_count - item.upper_outlier_count - 1)

        # Indexes of upper outlier labels.
        if layout_pr.is_outliers_visible:
            self.fill_upper_outlier_label_indexes(item, categoryFirstLabelIndex, indexes)

        additional_labels_first_index = categoryFirstLabelIndex + value_count

        # Indexes of lower quantile, median, upper quantile labels.
        indexes.add(additional_labels_first_index)
        indexes.add(additional_labels_first_index + 1)
        indexes.add(additional_labels_first_index + 2)

        # Index of mean label.
        if layout_pr.is_mean_marker_visible:
            indexes.add(additional_labels_first_index + 3)

    @staticmethod
    def fill_lower_outlier_label_indexes(plot: BoxAndWhiskerPlot, categoryFirstLabelIndex: int, indexes: IntList) -> None:
        for i in range(plot.lower_outlier_count):
            # Skip duplicates.
            if i == 0 or not mathutil.are_equal(plot.values[i], plot.values[i - 1]):
                indexes.add(categoryFirstLabelIndex + i)

    @staticmethod
    def fill_non_outlier_label_indexes(plot: BoxAndWhiskerPlot, categoryFirstLabelIndex: int, indexes: IntList) -> None:
        # The extremes are not included into the cycle.
        for i in range(plot.lower_outlier_count + 1, len(plot.values) - plot.upper_outlier_count - 1):
            # Skip duplicates.
            if not mathutil.are_equal(plot.values[i], plot.values[i - 1]):
                indexes.add(categoryFirstLabelIndex + i)

    @staticmethod
    def fill_upper_outlier_label_indexes(item: BoxAndWhiskerPlot, categoryFirstLabelIndex: int, indexes: IntList) -> None:
        value_count = len(item.values)

        for i in range(value_count - item.upper_outlier_count, value_count):
            # C# reads Values[i - 1] here, which throws for i == 0 or a negative i;
            # Python would wrap a negative index around, so check the bounds.
            if not 1 <= i < value_count:
                raise IndexError("Index was outside the bounds of the array.")
            # Skip duplicates.
            if not mathutil.are_equal(item.values[i], item.values[i - 1]):
                indexes.add(categoryFirstLabelIndex + i)

    def get_chart_ex_data_label_count(self) -> ChartSeriesHelper.ItemCountInfo:
        series = self.__series
        layout_type = series.layout_type

        if layout_type in (SeriesLayout.BoxWhisker, SeriesLayout.Treemap):
            label_indexes = self.get_label_indexes_determined_by_data()

            count = label_indexes.count
            last_index = count - 1
            if not 0 <= last_index < count:
                raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
            last_used_label_index = label_indexes[last_index]

            # Calc labels that have unused indexes but have non-default formatting.
            for label in series.data_labels.materialized_data_labels:
                if label_indexes.binary_search(label.index) < 0 and label.has_non_default_formatting:
                    count += 1
        else:
            # For other chart types, number of labels equals to number of data points.
            count = self.get_chart_ex_data_point_count()
            last_used_label_index = count - 1

        return ChartSeriesHelper.ItemCountInfo(count, last_used_label_index)

    def get_chart_ex_data_point_count(self) -> int:
        series = self.__series
        layout_type = series.layout_type

        if layout_type == SeriesLayout.BoxWhisker:
            category_count = series.data_analyzer.get_unique_category_count(series.x.values, True)
            return series.x.values.last_non_empty_value_index + 1 + category_count * self.BoxWhiskerSpecialPointCount

        if layout_type == SeriesLayout.Treemap:
            categories = series.data_analyzer.get_categories(series.x.values)
            return len(categories)

        if layout_type == SeriesLayout.ClusteredColumn:
            if series.layout_pr.is_aggregation:
                # Pareto chart
                return series.data_analyzer.get_unique_category_count(series.x.values, False)
            # Histogram chart
            return self.get_histogram_data_point_count()

        if layout_type == SeriesLayout.ParetoLine:
            # It seems it is not possible to display data labels for a pareto line in MS Word.
            return 0

        if layout_type == SeriesLayout.Sunburst:
            categories = series.data_analyzer.get_categories(series.x.values)
            return len(categories)

        if layout_type in (SeriesLayout.Funnel, SeriesLayout.RegionMap, SeriesLayout.Waterfall):
            return series.value_count

        return series.value_count

    def get_data_label_count(self) -> ChartSeriesHelper.ItemCountInfo:
        # VBA does not count deleted/hidden labels of Word 2016 charts, but counts for old charts. This is determined
        # by differences in the way that such labels are represented in format. This different behaviour for different
        # chart types looks as not correct, so let's always count them for now.
        series = self.__series
        if series is None or series.chart is None or not series.has_data_labels:
            return ChartSeriesHelper.ItemCountInfo(0)

        if series.chart.chart_type == DmlChartType.ChartExChart:
            return self.get_chart_ex_data_label_count()

        count = series.value_count

        # OfPieChart contains additional label that represents sum of two smallest values.
        if series.chart.chart_type == DmlChartType.OfPieChart and count > 2:
            count += 1

        return ChartSeriesHelper.ItemCountInfo(count)

    def get_data_point_count(self) -> int:
        series = self.__series
        if series is None or series.chart is None:
            return 0

        if series.chart.chart_type == DmlChartType.ChartExChart:
            return self.get_chart_ex_data_point_count()

        count = series.value_count

        # OfPieChart contains additional point that represents sum of two smallest values.
        return (count + 1) if (series.chart.chart_type == DmlChartType.OfPieChart and count > 2) else count

    def get_histogram_data_point_count(self) -> int:
        series = self.__series
        binning = series.layout_pr.binning

        if binning.bin_count > 0:
            return binning.bin_count
        elif not math.isnan(binning.bin_size):

            value_range = series.data_analyzer.get_value_range(series.x.values)
            if value_range is None:
                return 0

            size = abs(binning.bin_size)
            additional_count = 0

            min_value = value_range.start
            if not binning.underflow.is_null_or_auto:
                min_value = binning.underflow.value
                additional_count += 1

            max_value = value_range.end
            if not binning.overflow.is_null_or_auto:
                max_value = binning.overflow.value
                additional_count += 1

            if max_value < min_value:
                max_value = min_value

            # IEEE division as C# does it: a zero bin size gives an infinity or NaN, not an exception.
            span = max_value - min_value
            if size != 0.0:
                quotient = span / size
            elif span > 0.0:
                quotient = math.inf
            elif span < 0.0:
                quotient = -math.inf
            else:
                quotient = math.nan

            # Calc with rounding to greater value: (int)Math.Ceiling(...) saturates, and NaN gives 0.
            if math.isnan(quotient):
                ceiled = 0
            else:
                rounded = math.ceil(quotient) if math.isfinite(quotient) else quotient
                ceiled = max(-2**31, min(2**31 - 1, rounded))

            # The int addition wraps, as C# does in an unchecked context.
            return ((ceiled + additional_count + 2**31) & 0xFFFFFFFF) - 2**31
        else:
            # If bins are not defined explicitly, MS Word uses some algorithm of calculation high
            # bound and bin size, we just return max value got experimentally for now.
            max_automatic_bin_count = 11
            return max_automatic_bin_count

    def get_label_indexes_determined_by_data(self) -> IntList:
        series = self.__series
        if series is None:
            return None

        if series.chart.chart_type != DmlChartType.ChartExChart:
            return None

        # It seems only charts of the following two Word 2016 types can have unused label indexes.
        layout_type = series.layout_type

        if layout_type == SeriesLayout.BoxWhisker:
            # It seems the behaviour of MS Word is more complex than the implemented below and depends on chart
            # size: labels that are too near to other ones are not displayed. Skip it for now.

            # See, for example, https://www150.statcan.gc.ca/n1/edu/power-pouvoir/ch12/5214889-eng.htm for
            # naming of elements of a Box and Whisker plot.


            indexes = IntList()

            items = series.data_analyzer.get_box_and_whisker_plots(
                series.x.values, series.y.values, series.layout_pr.quartile_method)
            category_first_label_index = 0

            for item in items:
                self.fill_box_and_whisker_plot_label_indexes(item, category_first_label_index, indexes)
                category_first_label_index += len(item.values) + 4

            return indexes

        if layout_type == SeriesLayout.Treemap:

            return self.get_treemap_label_indexes()

        return None

    def get_treemap_label_indexes(self) -> IntList:
        indexes = IntList()
        stem_level = 1
        categories = self.__series.data_analyzer.get_categories(self.__series.x.values)

        # Stem labels are not shown in a Treemap charts: exclude their indexes.
        for index, category in enumerate(categories):
            if category.level_index != stem_level:
                indexes.add(index)

        return indexes