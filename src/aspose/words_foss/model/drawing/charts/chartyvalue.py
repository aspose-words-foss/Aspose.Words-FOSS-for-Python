from __future__ import annotations

import datetime
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartyvaluetype import ChartYValueType
else:
    ChartYValueType = _lazy_import(globals(), 'ChartYValueType', 'aspose.words_foss.model.drawing.charts.chartyvaluetype', 'ChartYValueType')


def _int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class ChartYValue:
    def __init__(self) -> None:
        self.__value_type: ChartYValueType = ChartYValueType(0)
        self.__double_value: float = math.nan
        self.__date_time_value: datetime.datetime = datetime.datetime.min
        self.__time_value: datetime.timedelta = datetime.timedelta(0)

    @property
    def date_time_value(self) -> datetime.datetime:
        return self.__date_time_value

    @property
    def double_value(self) -> float:
        return self.__double_value

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False

        y_value: ChartYValue = obj
        if self.value_type != y_value.value_type:
            return False

        vt = self.value_type
        if vt == ChartYValueType.Double:
            a = self.__double_value
            b = y_value.__double_value
            return a == b or (math.isnan(a) and math.isnan(b))
        if vt == ChartYValueType.DateTime:
            return self.__date_time_value == y_value.__date_time_value
        if vt == ChartYValueType.Time:
            return self.__time_value == y_value.__time_value
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @staticmethod
    def from_date_time(value: datetime.datetime) -> ChartYValue:
        y_value = ChartYValue()
        y_value.__date_time_value = value
        y_value.__value_type = ChartYValueType.DateTime
        return y_value

    @staticmethod
    def from_double(value: float) -> ChartYValue:
        y_value = ChartYValue()
        y_value.__double_value = value
        y_value.__value_type = ChartYValueType.Double
        return y_value

    @staticmethod
    def from_time_span(value: datetime.timedelta) -> ChartYValue:
        y_value = ChartYValue()
        y_value.__time_value = value
        y_value.__value_type = ChartYValueType.Time
        return y_value

    def get_hash_code(self) -> int:
        hash_code = _int32(31 * int(self.value_type))
        vt = self.value_type
        if vt == ChartYValueType.Double:
            value = self.__double_value
            element = 0x7FF8000000000000 if math.isnan(value) else hash(value)
            return _int32(hash_code + element)
        if vt == ChartYValueType.DateTime:
            return _int32(hash_code + hash(self.__date_time_value))
        if vt == ChartYValueType.Time:
            return _int32(hash_code + hash(self.__time_value))
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def time_value(self) -> datetime.timedelta:
        return self.__time_value

    @property
    def value_type(self) -> ChartYValueType:
        return self.__value_type