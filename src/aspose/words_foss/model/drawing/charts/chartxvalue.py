from __future__ import annotations

import datetime
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartmultilevelvalue import ChartMultilevelValue
    from aspose.words_foss.model.drawing.charts.chartxvaluetype import ChartXValueType
    from dotnet.exceptions import ArgumentNullException
else:
    ChartXValueType = _lazy_import(globals(), 'ChartXValueType', 'aspose.words_foss.model.drawing.charts.chartxvaluetype', 'ChartXValueType')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


def _to_int32(value: int) -> int:
    value &= 0xFFFFFFFF
    if value & 0x80000000:
        return value - 0x100000000
    return value


def _double_equals(first: float, second: float) -> bool:
    return first == second or (math.isnan(first) and math.isnan(second))


def _double_hash(value: float) -> int:
    if math.isnan(value):
        return 0x7FF80000
    return hash(value)


class ChartXValue:
    def __init__(self) -> None:
        self.__value_type: ChartXValueType = ChartXValueType(0)
        self.__string_value: str = None
        self.__double_value: float = float("nan")
        self.__date_time_value: datetime.datetime = datetime.datetime.min
        self.__time_value: datetime.timedelta = datetime.timedelta(0)
        self.__multilevel_value: ChartMultilevelValue = None

    @property
    def date_time_value(self) -> datetime.datetime:
        return self.__date_time_value

    @property
    def double_value(self) -> float:
        return self.__double_value

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        elif obj is self:
            return True
        elif type(obj) is not type(self):
            return False

        x_value: ChartXValue = obj
        if self.value_type != x_value.value_type:
            return False

        value_type = self.value_type
        if value_type == ChartXValueType.String:
            return self.__string_value == x_value.__string_value
        elif value_type == ChartXValueType.Double:
            return _double_equals(self.__double_value, x_value.__double_value)
        elif value_type == ChartXValueType.DateTime:
            return self.__date_time_value == x_value.__date_time_value
        elif value_type == ChartXValueType.Time:
            return self.__time_value == x_value.__time_value
        elif value_type == ChartXValueType.Multilevel:
            return self.__multilevel_value.equals(x_value.__multilevel_value)
        else:
            return False

    @staticmethod
    def from_date_time(value: datetime.datetime) -> ChartXValue:
        x_value = ChartXValue()
        x_value.__date_time_value = value
        x_value.__value_type = ChartXValueType.DateTime
        return x_value

    @staticmethod
    def from_double(value: float) -> ChartXValue:
        x_value = ChartXValue()
        x_value.__double_value = value
        x_value.__value_type = ChartXValueType.Double
        return x_value

    @staticmethod
    def from_multilevel_value(value: ChartMultilevelValue) -> ChartXValue:
        if value is None:
            raise ArgumentNullException("value")

        x_value = ChartXValue()
        x_value.__multilevel_value = value
        x_value.__value_type = ChartXValueType.Multilevel
        return x_value

    @staticmethod
    def from_string(value: str) -> ChartXValue:
        x_value = ChartXValue()
        x_value.__string_value = value
        x_value.__value_type = ChartXValueType.String
        return x_value

    @staticmethod
    def from_time_span(value: datetime.timedelta) -> ChartXValue:
        x_value = ChartXValue()
        x_value.__time_value = value
        x_value.__value_type = ChartXValueType.Time
        return x_value

    def get_hash_code(self) -> int:
        value_type = self.__value_type
        hash_value = _to_int32(31 * int(value_type))
        if value_type == ChartXValueType.String:
            text_hash = hash(self.__string_value) if self.__string_value is not None else 0
            return _to_int32(hash_value + text_hash)
        elif value_type == ChartXValueType.Double:
            return _to_int32(hash_value + _double_hash(self.__double_value))
        elif value_type == ChartXValueType.DateTime:
            return _to_int32(hash_value + hash(self.__date_time_value))
        elif value_type == ChartXValueType.Time:
            return _to_int32(hash_value + hash(self.__time_value))
        elif value_type == ChartXValueType.Multilevel:
            return _to_int32(hash_value + self.__multilevel_value.get_hash_code())
        else:
            return hash_value

    @property
    def multilevel_value(self) -> ChartMultilevelValue:
        return self.__multilevel_value

    @property
    def string_value(self) -> str:
        return self.__string_value

    @property
    def time_value(self) -> datetime.timedelta:
        return self.__time_value

    @property
    def value_type(self) -> ChartXValueType:
        return self.__value_type

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()