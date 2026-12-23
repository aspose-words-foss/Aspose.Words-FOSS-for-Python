from __future__ import annotations
import copy
import math
import struct

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartValue:
    NanStringValue: str = "#N/A"

    def __init__(self, index: int, valueType: DmlChartValueType) -> None:
        self.__index = index
        self.__value_type = valueType
        self.__collection = None

    def clone(self) -> "DmlChartValue":
        lhs = copy.copy(self)
        lhs.__collection = None
        return lhs

    @property
    def collection(self) -> "DmlChartValueCollection":
        return self.__collection

    @collection.setter
    def collection(self, value: "DmlChartValueCollection") -> None:
        self.__collection = value

    def compare_to(self, other: "DmlChartValue") -> int:
        x = self.value
        y = -1.7976931348623157e308 if other is None else other.value
        if x < y:
            test = -1
        elif x > y:
            test = 1
        elif x == y:
            test = 0
        elif math.isnan(x):
            test = 0 if math.isnan(y) else -1
        else:
            test = 1
        if test != 0:
            return test
        other_index = other.index
        if other_index < self.__index:
            return -1
        if other_index > self.__index:
            return 1
        return 0

    @property
    def float_value(self) -> float:
        value = self.value
        try:
            return struct.unpack("f", struct.pack("f", value))[0]
        except OverflowError:
            return math.copysign(math.inf, value)

    def get_level_value(self, levelIndex: int) -> "DmlChartValue":
        if levelIndex < 0 or levelIndex >= self.levels_count:
            from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
            return DmlChartDummyValue(self.index, self.value)
        return self

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        if self.__index == value:
            return
        self.__index = value
        self.mark_collection_as_changed()

    @property
    def is_date(self) -> bool:
        return False

    @property
    def is_na_n(self) -> bool:
        return math.isnan(self.value)

    @staticmethod
    def is_null_or_na_n(value: "DmlChartValue") -> bool:
        return value is None or value.is_na_n

    @staticmethod
    def is_null_or_none(value: "DmlChartValue") -> bool:
        return value is None or value.value_type == DmlChartValueType.None_

    @property
    def is_visible(self) -> bool:
        return True

    @property
    def levels_count(self) -> int:
        return 1

    def mark_collection_as_changed(self) -> None:
        if self.__collection is not None:
            self.__collection.mark_as_changed()

    @property
    def string_value(self) -> str:
        raise NotImplementedError

    @property
    def value(self) -> float:
        raise NotImplementedError

    @property
    def value_type(self) -> DmlChartValueType:
        return self.__value_type