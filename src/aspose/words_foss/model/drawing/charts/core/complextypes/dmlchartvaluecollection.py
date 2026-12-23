from __future__ import annotations

import copy
from typing import Iterator

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalevelproperties import DmlChartDataLevelProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator import is_date_format
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue import DmlChartMultiLvlValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DmlChartDataLevelProperties = _lazy_import(globals(), 'DmlChartDataLevelProperties', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalevelproperties', 'DmlChartDataLevelProperties')
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    is_date_format = _lazy_import(globals(), 'is_date_format', 'aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator', 'is_date_format')
    DmlChartMultiLvlValue = _lazy_import(globals(), 'DmlChartMultiLvlValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue', 'DmlChartMultiLvlValue')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')


def _store_value(values: IntToObjDictionary[DmlChartValue], index: int, value: DmlChartValue) -> None:
    # C# `values[index] = value`: the indexer replaces an entry that is already there.
    values.remove(index)
    values.add(index, value)


class DmlChartValueCollection(DmlExtensionListSource):
    __max_chart_ex_level_count: int = 3

    def __init__(self, valueType: DmlChartValueType) -> None:
        DmlExtensionListSource.__init__(self)
        self.__last_non_empty_value_index: int = -1
        self.__values: IntToObjDictionary[DmlChartValue] = IntToObjDictionary()
        self.__value_type: DmlChartValueType = valueType
        self.__level_properties: list[DmlChartDataLevelProperties] = []
        self.__value_change_count: int = 0

    def add(self, value: DmlChartValue) -> None:
        if value is None:
            return

        _store_value(self.__values, value.index, value)

        if value.index > self.last_non_empty_value_index:
            self.last_non_empty_value_index = value.index

        self.mark_as_changed()
        value.collection = self

    def add_level_properties(self, levelProperties: DmlChartDataLevelProperties) -> None:
        if self.__level_properties is None:
            self.__level_properties = []

        self.__level_properties.append(levelProperties)

    def add_missing_levels_to_collection_or_value(self, value: DmlChartValue) -> None:
        multi_level_value = value if isinstance(value, DmlChartMultiLvlValue) else None
        if multi_level_value is None:
            return

        while len(self.__level_properties) > multi_level_value.levels_count:
            multi_level_value.levels.insert(0, None)

        # Make number of levels the same in the inserting and existing values.
        level_count = -1
        for current_value in self.__values.values:
            current_multilevel_value = current_value if isinstance(current_value, DmlChartMultiLvlValue) else None
            if current_multilevel_value is None:
                continue

            if level_count < 0:
                level_count = current_multilevel_value.levels_count
            else:
                pass

            while current_multilevel_value.levels_count < multi_level_value.levels_count:
                current_multilevel_value.levels.insert(0, None)

        while multi_level_value.levels_count < level_count:
            multi_level_value.levels.insert(0, None)

        # Create LastLevelProperties if it does not exist yet.
        last_level_properties = self.last_level_properties
        while len(self.__level_properties) < multi_level_value.levels_count:
            self.__level_properties.append(last_level_properties.clone())

    def add_null_aware(self, value: DmlChartValue, index: int) -> None:
        if value is not None:
            self.add_missing_levels_to_collection_or_value(value)
            self.add(value)
        else:
            self.__values.remove(index)

            if self.__last_non_empty_value_index == index:
                self.calculate_last_non_empty_value_index()

            self.mark_as_changed()

    def calculate_last_non_empty_value_index(self) -> None:
        last_index = -1
        for current_value in self.__values.values:
            if last_index < current_value.index:
                last_index = current_value.index

        self.last_non_empty_value_index = last_index

    def clear(self) -> None:
        # Remove the all level properties except the last one.
        while self.__level_properties is not None and len(self.__level_properties) > 1:
            del self.__level_properties[0]

        self.__last_non_empty_value_index = -1
        self.value_count = 0
        self.__values.clear()

        self.mark_as_changed()

    def clone(self) -> DmlChartValueCollection:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue import DmlChartMultiLvlNumValue

        lhs = copy.copy(self)
        lhs.__values = IntToObjDictionary()

        if self.__level_properties is not None:
            lhs.__level_properties = []
            for properties in self.__level_properties:
                lhs.__level_properties.append(properties.clone())

        for value in self.__values.values:
            cloned_value = value.clone()
            cloned_value.collection = lhs

            num_value = cloned_value if isinstance(cloned_value, DmlChartMultiLvlNumValue) else None
            if num_value is not None:
                num_value.set_level_properties(lhs.__level_properties)

            lhs.add(cloned_value)

        lhs.extensions = self.clone_extensions()

        return lhs

    def fill_with_dummy_values(self) -> None:

        for i in range(self.value_count):
            self.add(DmlChartDummyValue(i, float(i + 1)))

    @property
    def format_code(self) -> str:
        return self.last_level_properties.format_code

    @format_code.setter
    def format_code(self, value: str) -> None:
        if self.format_code == value:
            return

        self.mark_as_changed()

        # All levels have the same data type, let's use the same format.
        for level_properties in self.__level_properties:
            level_properties.format_code = value

    def get_enumerator(self) -> Iterator[DmlChartValue]:
        return iter(self.__values.values)

    def __iter__(self) -> Iterator[DmlChartValue]:
        return iter(self.get_enumerator())

    def get_first_not_null_value(self) -> DmlChartValue:
        for i in range(self.last_non_empty_value_index + 1):
            if not DmlChartValue.is_null_or_na_n(self[i]):
                return self[i]

        return None

    @property
    def has_non_empty_values(self) -> bool:
        return self.non_empty_value_count > 0

    def insert(self, index: int, value: DmlChartValue) -> None:
        values = IntToObjDictionary(self.__values.count + 1)

        for current_value in self.__values.values:
            if current_value.index >= index:
                current_value.index += 1

            _store_value(values, current_value.index, current_value)

        self.__values = values

        if value is not None:
            self.add_missing_levels_to_collection_or_value(value)
            values.add(index, value)
            value.collection = self
            self.__last_non_empty_value_index = max(self.__last_non_empty_value_index + 1, index)
        else:
            if index < self.__last_non_empty_value_index:
                self.__last_non_empty_value_index += 1

        self.value_count += 1

        self.mark_as_changed()

    @property
    def is_date(self) -> bool:
        return is_date_format(self.format_code)

    @property
    def last_level_properties(self) -> DmlChartDataLevelProperties:
        if len(self.__level_properties) == 0:
            self.__level_properties.append(DmlChartDataLevelProperties())

        return self.__level_properties[len(self.__level_properties) - 1]

    @property
    def last_non_empty_value_index(self) -> int:
        return self.__last_non_empty_value_index

    @last_non_empty_value_index.setter
    def last_non_empty_value_index(self, value: int) -> None:
        self.__last_non_empty_value_index = value

        if self.value_count <= self.__last_non_empty_value_index:
            self.value_count = self.__last_non_empty_value_index + 1

    @property
    def level_properties(self) -> list[DmlChartDataLevelProperties]:
        return self.__level_properties

    def mark_as_changed(self) -> None:
        self.__value_change_count += 1

    @property
    def non_empty_value_count(self) -> int:
        return self.__values.count

    def remove(self, index: int) -> None:
        if self.value_count > index:
            self.value_count -= 1

        if index > self.__last_non_empty_value_index:
            return

        last_index = -1
        values = IntToObjDictionary(self.__values.count)

        for value in self.__values.values:
            if value.index == index:
                continue

            if value.index > index:
                value.index -= 1

            _store_value(values, value.index, value)

            if last_index < value.index:
                last_index = value.index

        self.__values = values
        self.__last_non_empty_value_index = last_index

        self.mark_as_changed()

    def set_value_count_for_all_levels(self, valueCount: int, levelCount: int) -> None:
        for i in range(levelCount):
            if i >= len(self.__level_properties):
                self.__level_properties.append(DmlChartDataLevelProperties())

            self.__level_properties[i].value_count = valueCount

    @property
    def value_change_count(self) -> int:
        return self.__value_change_count

    @property
    def value_count(self) -> int:
        # It seems the last level always contains real data. The other levels may have some intermediate or
        # calculated data, for example, the 'size' dimension of Model\Charts\Word2016Charts\BoxWhisker.docx
        return self.last_level_properties.value_count

    @value_count.setter
    def value_count(self, value: int) -> None:
        if self.value_count == value:
            return

        self.mark_as_changed()

        # It seems the last level always contains real data. The other levels may have some intermediate or
        # calculated data, for example, the 'size' dimension of Model\Charts\Word2016Charts\BoxWhisker.docx
        # Let's keep those unknown levels for now, just update their value count.
        for level_properties in self.__level_properties:
            if level_properties.value_count >= self.last_level_properties.value_count:
                level_properties.value_count = value

    @property
    def value_type(self) -> DmlChartValueType:
        return self.__value_type

    @value_type.setter
    def value_type(self, value: DmlChartValueType) -> None:
        if self.__value_type == value:
            return

        self.__value_type = value
        self.mark_as_changed()

    def __getitem__(self, index: int) -> DmlChartValue:
        return self.__values[index]