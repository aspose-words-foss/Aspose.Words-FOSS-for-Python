from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.doublelist import DoubleList
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.auto.stringlist import StringList
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.boxandwhiskerplot import BoxAndWhiskerPlot
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod import QuartileMethod
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    DoubleList = _lazy_import(globals(), 'DoubleList', 'aspose.foundation.collections.auto.doublelist', 'DoubleList')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    StringList = _lazy_import(globals(), 'StringList', 'aspose.foundation.collections.auto.stringlist', 'StringList')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    BoxAndWhiskerPlot = _lazy_import(globals(), 'BoxAndWhiskerPlot', 'aspose.words_foss.model.drawing.charts.core.boxandwhiskerplot', 'BoxAndWhiskerPlot')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    QuartileMethod = _lazy_import(globals(), 'QuartileMethod', 'aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod', 'QuartileMethod')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue import DmlChartMultiLvlValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection


class DmlChartDataAnalyzer_partial_part_1:
    @staticmethod
    def add_if_not_exists(sortedList: StringList, value: str) -> None:
        index = sortedList.binary_search(value)
        if index < 0:
            sortedList.insert(~index, value)

    @staticmethod
    def calculate_box_and_whisker_plot(category: str, values: DoubleList, quartileMethod: QuartileMethod) -> BoxAndWhiskerPlot:

        if values.count == 1:
            value = values[0]
            return BoxAndWhiskerPlot(category, value, value, value, value, value, value, 0, 0, values.to_array())

        include_median = quartileMethod == QuartileMethod.InclusiveMedian

        values.sort()
        midpoint = values.count // 2
        if values.count % 2 == 0:
            median = (values[midpoint] + values[midpoint - 1]) / 2
        else:
            median = values[midpoint]

        total = 0.0
        for i in range(values.count):
            total += values[i]
        mean = total / values.count

        if values.count <= 3:
            last_index = values.count - 1
            lower_quartile = (values[0] + median) / 2 if include_median else values[0]
            upper_quartile = (values[last_index] + median) / 2 if include_median else values[last_index]
            return BoxAndWhiskerPlot(category, values[0], lower_quartile, median, upper_quartile,
                                     values[last_index], mean, 0, 0, values.to_array())

        quarter = (midpoint + (1 if include_median else 0)) // 2
        quarter3 = values.count - 1 - quarter
        case_index = (values.count + (2 if include_median else 0)) % 4
        if case_index == 0:
            q1 = (values[quarter] + 3 * values[quarter - 1]) / 4
            q3 = (values[quarter3] + 3 * values[quarter3 + 1]) / 4
        elif case_index == 1:
            q1 = (values[quarter] + values[quarter - 1]) / 2
            q3 = (values[quarter3] + values[quarter3 + 1]) / 2
        elif case_index == 2:
            q1 = (3 * values[quarter] + values[quarter - 1]) / 4
            q3 = (3 * values[quarter3] + values[quarter3 + 1]) / 4
        else:
            q1 = values[quarter]
            q3 = values[quarter3]

        lower_extreme = q1 - 1.5 * (q3 - q1)
        lower_outlier_count = 0
        while values[lower_outlier_count] < lower_extreme:
            lower_outlier_count += 1
        lower_extreme = values[lower_outlier_count]

        upper_extreme = q3 + 1.5 * (q3 - q1)
        index = values.count - 1
        while values[index] > upper_extreme:
            index -= 1
        upper_extreme = values[index]
        upper_outlier_count = values.count - index - 1

        return BoxAndWhiskerPlot(category, lower_extreme, q1, median, q3, upper_extreme, mean,
                                 lower_outlier_count, upper_outlier_count, values.to_array())

    def get_box_and_whisker_plots(self, categories: DmlChartValueCollection, values: DmlChartValueCollection, quartileMethod: QuartileMethod) -> list[BoxAndWhiskerPlot]:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer


        result = []
        cached = self._DmlChartDataAnalyzer__cached_box_and_whisker_plots
        if (cached is not None) and cached.is_actual(categories, values, quartileMethod):
            result.extend(cached.plots)
            return result

        category_by_index = {}
        for value in categories:
            multi_level_value = value
            category_by_index[multi_level_value.index] = multi_level_value.string_value

        values_by_category = StringToObjDictionary()

        for value in values:
            multi_level_value = value

            # Categories are case sensitive. It seems nulls are possible.
            category = self.null_to_empty_string(
                dictionaryextension.get_value_or_null(category_by_index, multi_level_value.index))

            category_values = values_by_category[category]
            if category_values is None:
                category_values = DoubleList()
                values_by_category.add(category, category_values)

            category_values.add(multi_level_value.value)

        enumerator = values_by_category.get_enumerator()
        while enumerator.move_next():
            result.append(self.calculate_box_and_whisker_plot(
                enumerator.current_key, enumerator.current_value, quartileMethod))

        self._DmlChartDataAnalyzer__cached_box_and_whisker_plots = DmlChartDataAnalyzer.CachedBoxAndWhiskerPlots(
            list(result), categories, values, quartileMethod)
        return result

    def get_box_whisker_category_info(self, xValues: DmlChartValueCollection, yValues: DmlChartValueCollection, valueIndex: int) -> DmlChartDataAnalyzer.AggregatedCategory:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer

        # The method is used for the multi-level point type only.

        x_value = xValues[valueIndex]
        target_category_name = self.null_to_empty_string(x_value.levels[0]) if x_value is not None else ''

        categories = []
        # A label for an empty Y value in a Box&Whisker chart has the largest index: use double.MaxValue here.
        y_value = yValues[valueIndex]
        value_y = y_value.value if y_value is not None else 1.7976931348623157e308

        target_category = DmlChartDataAnalyzer.AggregatedCategory()
        target_category.category_index = 2147483647
        target_category.is_single_value_category = True
        target_category.last_ordered_value_index = -1

        # Calculate the category index and chart data value index assuming that the chart values are grouped
        # into categories by their X value with sorting chart data values within a category by their Y value.
        # The categories are arranged in the order they appear in the data.
        for i in range(max(valueIndex, xValues.last_non_empty_value_index) + 1):
            value = xValues[i]

            # If there is a missing point, it is intended that it has an empty category.
            category_name = self.null_to_empty_string(value.levels[0]) if value is not None else ''

            y_point = yValues[i]
            y = y_point.value if y_point is not None else 1.7976931348623157e308
            category_index = DmlChartDataAnalyzer.find_or_create_category(categories, category_name, 0, i)

            if category_name != target_category_name:
                if category_index < target_category.category_index:
                    # The processing value has a point/label before than a point/label of the data value with
                    # index valueIndex.
                    target_category.ordered_value_index += 1
                    target_category.last_ordered_value_index += 1

                continue

            # If the processing value has the same category, and its Y value is less than Y value of the data value
            # with the index valueIndex, its point/label is located before the value valueIndex.
            if (y < value_y) or ((i < valueIndex) and mathutil.are_equal(y, value_y)):
                target_category.ordered_value_index += 1

            target_category.last_ordered_value_index += 1

            target_category.category_index = category_index
            if i != valueIndex:
                target_category.is_single_value_category = False

        target_category.category_count = len(categories)

        return target_category

    def get_categories(self, collection: DmlChartValueCollection) -> list[DmlChartDataAnalyzer.Category]:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer


        categories = []
        cached = self._DmlChartDataAnalyzer__cached_categories
        if (cached is not None) and cached.is_actual(collection):
            categories.extend(cached.categories)
            return categories

        # Sort values by index.
        values = self.get_sorted_multi_level_values(collection)

        previous_value_levels = {}

        for multi_level_value in values:
            is_higher_level_different = False
            # Categories are returned from higher level to lower; levels are stored in reverse order.
            for i in range(multi_level_value.levels_count - 1, -1, -1):
                level = multi_level_value.levels[i]
                if not level:
                    continue

                # A level has its own category if it or any higher level differs from the previous value's level.
                # All lowest levels have own categories.
                if is_higher_level_different or (level != previous_value_levels.get(i)) or (i == 0):
                    categories.append(DmlChartDataAnalyzer.Category(level, len(categories), i, multi_level_value.index))
                    previous_value_levels[i] = level
                    is_higher_level_different = True

        self._DmlChartDataAnalyzer__cached_categories = DmlChartDataAnalyzer.CachedCategories(list(categories), collection)
        return categories

    def get_pareto_category_info(self, xValues: DmlChartValueCollection, yValues: DmlChartValueCollection, valueIndex: int) -> DmlChartDataAnalyzer.AggregatedCategory:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer


        x_value_level = len(xValues.level_properties) - 1

        x_value = xValues[valueIndex]
        if x_value is None:
            return None  # No point for this value.

        if not 0 <= x_value_level < len(x_value.levels):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")

        target_category_name = self.null_to_empty_string(x_value.levels[x_value_level])
        if target_category_name == '':
            return None  # No point for this value.

        categories = []

        target_category = DmlChartDataAnalyzer.AggregatedCategory()
        target_category.is_single_value_category = True

        # Calculate the category index assuming that the chart values are grouped into categories by their X value
        # with sorting the categories by total Y value.
        for i in range(max(valueIndex, xValues.last_non_empty_value_index) + 1):
            value = xValues[i]
            if value is None:
                continue

            category_name = self.null_to_empty_string(value.levels[x_value_level])
            if category_name == '':
                continue

            category_index = DmlChartDataAnalyzer.find_or_create_category(categories, category_name, x_value_level, i)
            y_point = yValues[i]
            if y_point is not None:
                categories[category_index].total_y += y_point.value

            if (i != valueIndex) and (category_name == target_category_name):
                target_category.is_single_value_category = False

        # Sort the categories by total Y value, descending.
        categories.sort(key=lambda category: category.total_y, reverse=True)
        target_category.category_index = DmlChartDataAnalyzer.find_category(categories, target_category_name)
        target_category.category_count = len(categories)

        return target_category

    @staticmethod
    def get_sorted_multi_level_values(collection: DmlChartValueCollection) -> list[DmlChartMultiLvlValue]:

        values = []
        for multi_level_value in collection:
            values.append(multi_level_value)

        # Sort values by index.
        values.sort(key=lambda item: item.index)
        return values

    @staticmethod
    def get_total_item_count(uniqueValuesByLevels: IntToObjDictionary[StringList]) -> int:
        count = 0
        for level_list in uniqueValuesByLevels.values:
            count += level_list.count
        return count

    def get_unique_category_count(self, collection: DmlChartValueCollection, calcEmptyCategories: bool) -> int:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer


        cached = self._DmlChartDataAnalyzer__cached_unique_category_count
        if (cached is not None) and cached.is_actual(collection, calcEmptyCategories):
            return cached.count

        # Sort values by index.
        values = self.get_sorted_multi_level_values(collection)

        unique_values_by_levels = IntToObjDictionary()
        last_index = -1
        add_empty_categories = False

        for multi_level_value in values:
            # If there is a missing point, it is intended that it has an empty category.
            add_empty_categories = add_empty_categories or (
                calcEmptyCategories and (multi_level_value.index != last_index + 1))
            last_index = multi_level_value.index

            for level_index in range(multi_level_value.levels_count):
                level = self.null_to_empty_string(multi_level_value.levels[level_index])

                if (level == '') and (not calcEmptyCategories):
                    continue

                level_list = unique_values_by_levels[level_index]
                if level_list is None:
                    level_list = StringList()
                    unique_values_by_levels.add(level_index, level_list)

                self.add_if_not_exists(level_list, level.upper())

        if add_empty_categories:
            for level_list in unique_values_by_levels.values:
                self.add_if_not_exists(level_list, '')

        count = self.get_total_item_count(unique_values_by_levels)
        self._DmlChartDataAnalyzer__cached_unique_category_count = DmlChartDataAnalyzer.CachedUniqueCategoryCount(
            count, collection, calcEmptyCategories)
        return count

    def get_value_range(self, collection: DmlChartValueCollection) -> DmlChartDataAnalyzer.ValueRange:
        from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer import DmlChartDataAnalyzer


        if not collection.has_non_empty_values:
            return None

        cached = self._DmlChartDataAnalyzer__cached_value_range
        if (cached is not None) and cached.is_actual(collection):
            return cached.range

        min_value = 1.7976931348623157e308
        max_value = -1.7976931348623157e308

        for value in collection:
            if collection.value_type == DmlChartValueType.MultiLvlNumeric:
                multi_level_value = value
                for level_value in multi_level_value.levels:
                    if level_value is None:
                        continue

                    numeric_value = float(level_value)
                    if numeric_value < min_value:
                        min_value = numeric_value
                    if numeric_value > max_value:
                        max_value = numeric_value
            else:
                numeric_value = value.value
                if numeric_value < min_value:
                    min_value = numeric_value
                if numeric_value > max_value:
                    max_value = numeric_value

        value_range = DmlChartDataAnalyzer.ValueRange(min_value, max_value)

        self._DmlChartDataAnalyzer__cached_value_range = DmlChartDataAnalyzer.CachedValueRange(value_range, collection)
        return value_range

    @staticmethod
    def null_to_empty_string(value: str) -> str:
        return value if value is not None else ''