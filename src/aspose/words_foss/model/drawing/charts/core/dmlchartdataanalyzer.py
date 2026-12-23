from __future__ import annotations

from typing import overload

from dotnet.collections import IComparer
from aspose.words_foss.model.drawing.charts.core.dmlchartdataanalyzer_partial_part_1 import DmlChartDataAnalyzer_partial_part_1
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.boxandwhiskerplot import BoxAndWhiskerPlot
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue import DmlChartMultiLvlValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod import QuartileMethod


class DmlChartDataAnalyzer(DmlChartDataAnalyzer_partial_part_1):
    __cached_value_range: DmlChartDataAnalyzer.CachedValueRange = None
    __cached_unique_category_count: DmlChartDataAnalyzer.CachedUniqueCategoryCount = None
    __cached_categories: DmlChartDataAnalyzer.CachedCategories = None
    __cached_box_and_whisker_plots: DmlChartDataAnalyzer.CachedBoxAndWhiskerPlots = None

    class AggregatedCategory:
        __category_count: int = 0
        __category_index: int = 0
        __is_single_value_category: bool = False
        __last_ordered_value_index: int = 0
        __ordered_value_index: int = 0

        @property
        def category_count(self) -> int:
            return self.__category_count

        @category_count.setter
        def category_count(self, value: int) -> None:
            self.__category_count = value

        @property
        def category_index(self) -> int:
            return self.__category_index

        @category_index.setter
        def category_index(self, value: int) -> None:
            self.__category_index = value

        @property
        def is_single_value_category(self) -> bool:
            return self.__is_single_value_category

        @is_single_value_category.setter
        def is_single_value_category(self, value: bool) -> None:
            self.__is_single_value_category = value

        @property
        def last_ordered_value_index(self) -> int:
            return self.__last_ordered_value_index

        @last_ordered_value_index.setter
        def last_ordered_value_index(self, value: int) -> None:
            self.__last_ordered_value_index = value

        @property
        def ordered_value_index(self) -> int:
            return self.__ordered_value_index

        @ordered_value_index.setter
        def ordered_value_index(self, value: int) -> None:
            self.__ordered_value_index = value

    class CachedValueBase:
        def __init__(self, collection: DmlChartValueCollection) -> None:
            self.__collection = collection
            self.__value_change_count = collection.value_change_count

        def is_actual(self, collection: DmlChartValueCollection) -> bool:
            return self.__collection is collection and self.__value_change_count == collection.value_change_count

    class CachedValueRange(CachedValueBase):
        def __init__(self, range: DmlChartDataAnalyzer.ValueRange, collection: DmlChartValueCollection) -> None:
            super().__init__(collection)
            self.__range = range

        @property
        def range(self) -> DmlChartDataAnalyzer.ValueRange:
            return self.__range

        @range.setter
        def range(self, value: DmlChartDataAnalyzer.ValueRange) -> None:
            self.__range = value

    class CachedUniqueCategoryCount(CachedValueBase):
        def __init__(self, count: int, collection: DmlChartValueCollection, isEmptyCategoriesIncluded: bool) -> None:
            super().__init__(collection)
            self.__count = count
            self.__is_empty_categories_included = isEmptyCategoriesIncluded

        @property
        def count(self) -> int:
            return self.__count

        @count.setter
        def count(self, value: int) -> None:
            self.__count = value

        @overload
        def is_actual(self, collection: DmlChartValueCollection, isEmptyCategoriesIncluded: bool, /) -> bool: ...
        @overload
        def is_actual(self, collection: DmlChartValueCollection, /) -> bool: ...
        def is_actual(self, collection: DmlChartValueCollection, isEmptyCategoriesIncluded: bool = ..., /) -> bool:
            if isEmptyCategoriesIncluded is Ellipsis:
                return DmlChartDataAnalyzer.CachedValueBase.is_actual(self, collection)
            return (DmlChartDataAnalyzer.CachedValueBase.is_actual(self, collection)
                    and self.__is_empty_categories_included == isEmptyCategoriesIncluded)

    class CachedCategories(CachedValueBase):
        def __init__(self, categories: list[DmlChartDataAnalyzer.Category], collection: DmlChartValueCollection) -> None:
            super().__init__(collection)
            self.__categories = categories

        @property
        def categories(self) -> list[DmlChartDataAnalyzer.Category]:
            return self.__categories

        @categories.setter
        def categories(self, value: list[DmlChartDataAnalyzer.Category]) -> None:
            self.__categories = value

    class CachedBoxAndWhiskerPlots:
        def __init__(self, plots: list[BoxAndWhiskerPlot], dataCategories: DmlChartValueCollection, dataValues: DmlChartValueCollection, quartileMethod: QuartileMethod) -> None:
            self.__plots = plots
            self.__data_categories = dataCategories
            self.__category_change_count = dataCategories.value_change_count
            self.__data_values = dataValues
            self.__value_change_count = dataValues.value_change_count
            self.__quartile_method = quartileMethod

        def is_actual(self, dataCategories: DmlChartValueCollection, dataValues: DmlChartValueCollection, quartileMethod: QuartileMethod) -> bool:
            return (
                self.__data_categories is dataCategories
                and self.__category_change_count == dataCategories.value_change_count
                and self.__data_values is dataValues
                and self.__value_change_count == dataValues.value_change_count
                and self.__quartile_method == quartileMethod
            )

        @property
        def plots(self) -> list[BoxAndWhiskerPlot]:
            return self.__plots

        @plots.setter
        def plots(self, value: list[BoxAndWhiskerPlot]) -> None:
            self.__plots = value

    class Category:
        __total_y: float = 0.0

        def __init__(self, name: str, index: int, levelIndex: int, firstRelatedValueIndex: int) -> None:
            self.__name = name
            self.__index = index
            self.__level_index = levelIndex
            self.__first_related_value_index = firstRelatedValueIndex

        @property
        def first_related_value_index(self) -> int:
            return self.__first_related_value_index

        @first_related_value_index.setter
        def first_related_value_index(self, value: int) -> None:
            self.__first_related_value_index = value

        @property
        def index(self) -> int:
            return self.__index

        @index.setter
        def index(self, value: int) -> None:
            self.__index = value

        @property
        def level_index(self) -> int:
            return self.__level_index

        @level_index.setter
        def level_index(self, value: int) -> None:
            self.__level_index = value

        @property
        def name(self) -> str:
            return self.__name

        @name.setter
        def name(self, value: str) -> None:
            self.__name = value

        @property
        def total_y(self) -> float:
            return self.__total_y

        @total_y.setter
        def total_y(self, value: float) -> None:
            self.__total_y = value

    class ValueRange:
        def __init__(self, start: float, end: float) -> None:
            self.__start = start
            self.__end = end

        @property
        def end(self) -> float:
            return self.__end

        @end.setter
        def end(self, value: float) -> None:
            self.__end = value

        @property
        def start(self) -> float:
            return self.__start

        @start.setter
        def start(self, value: float) -> None:
            self.__start = value

    class CategoryComparerByTotalYDesc(IComparer):
        def compare(self, value1: DmlChartDataAnalyzer.Category, value2: DmlChartDataAnalyzer.Category) -> int:
            if value1.total_y > value2.total_y:
                return -1

            if value1.total_y < value2.total_y:
                return 1

            return 0

    class DmlChartMultiLvlValueComparer(IComparer):
        def compare(self, value1: DmlChartMultiLvlValue, value2: DmlChartMultiLvlValue) -> int:
            return value1.index - value2.index

    @staticmethod
    def find_category(categories: list[DmlChartDataAnalyzer.Category], name: str) -> int:
        for i in range(len(categories)):
            if categories[i].name == name:
                return i

        return -1

    @staticmethod
    def find_or_create_category(categories: list[DmlChartDataAnalyzer.Category], name: str, levelIndex: int, valueIndex: int) -> int:
        index = DmlChartDataAnalyzer.find_category(categories, name)
        if index >= 0:
            return index

        category = DmlChartDataAnalyzer.Category(name, len(categories), levelIndex, valueIndex)
        categories.append(category)
        return category.index