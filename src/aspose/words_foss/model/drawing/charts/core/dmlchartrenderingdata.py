from __future__ import annotations

import copy
import datetime
import math
import sys
import unicodedata
from typing import Iterator, overload

from aspose.foundation.base import debug
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import get_date_from_double
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    get_date_from_double = _lazy_import(globals(), 'get_date_from_double', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'get_date_from_double')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')

_TICKS_PER_MILLISECOND = 10000
_MILLIS_PER_DAY = 86400000
_TICKS_PER_DAY = 864000000000
_TICKS_PER_HOUR = 36000000000
_TICKS_PER_MINUTE = 600000000
_TICKS_PER_SECOND = 10000000
_DOUBLE_ROUND_LIMIT = 1e16
_OA_DATE_MIN = -657435.0
_OA_DATE_MAX = 2958466.0


def _int_div(a: int, b: int) -> int:
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def _int_rem(a: int, b: int) -> int:
    remainder = abs(a) % abs(b)
    return -remainder if a < 0 else remainder


def _float_div(a: float, b: float) -> float:
    if b == 0.0:
        if a == 0.0 or math.isnan(a):
            return math.nan
        return math.copysign(math.inf, a) * math.copysign(1.0, b)
    return a / b


def _round_away_from_zero(value: float, digits: int) -> float:
    if abs(value) < _DOUBLE_ROUND_LIMIT:
        power10 = 10.0 ** digits
        value *= power10
        whole = float(math.trunc(value))
        fraction = value - whole
        if abs(fraction) >= 0.5:
            whole += math.copysign(1.0, fraction)
        value = whole / power10
    return value


def _ticks_of(value: datetime.datetime) -> int:
    delta = value - datetime.datetime(1, 1, 1)
    return ((delta.days * 86400 + delta.seconds) * 1000000 + delta.microseconds) * 10


def _from_ticks(ticks: int) -> datetime.datetime:
    return datetime.datetime(1, 1, 1) + datetime.timedelta(microseconds=_int_div(ticks, 10))


def _oa_date_millis(value: float) -> int:
    if not (value < _OA_DATE_MAX and value > _OA_DATE_MIN):
        raise ArgumentException("Not a valid OLE Automation Date.")
    millis = int(value * _MILLIS_PER_DAY + (0.5 if value >= 0 else -0.5))
    if millis < 0:
        millis -= _int_rem(millis, _MILLIS_PER_DAY) * 2
    return millis


class DmlChartRenderingData:
    def __init__(self, values: DmlChartValueCollection) -> None:
        self.__format_code: str = None
        self.__original_values: DmlChartValueCollection = values
        self.__values: DmlChartValueCollection = None
        self.__percentages: list[float] = None
        self.__is_replaced_by_date: bool = False

    def __getitem__(self, index: int) -> DmlChartValue:
        return self.values[index]

    def __iter__(self):
        return iter(self.get_enumerator())

    def add_dummy_data(self, valueCount: int) -> None:
        if self.is_date or self.has_non_empty_values:
            return
        self.value_count = max(valueCount, 1)
        self.fill_with_dummy_values()

    def add_value(self, value: DmlChartValue) -> None:
        self.prepare_for_modification()
        self.values.add(value)

    def change_collection_values(self, sourceValues: DmlChartValueCollection, valueType: DmlChartValueType, formatCode: str, isSourceLinked: bool) -> None:
        new_data = DmlChartValueCollection(valueType)
        for value in sourceValues.get_enumerator():
            num_value = value if isinstance(value, DmlChartNumValue) else None
            if num_value is None:
                continue
            if valueType == DmlChartValueType.String:
                new_data.add(self.get_string_value(num_value, formatCode, isSourceLinked))
            else:
                new_data.add(DmlChartNumValue(num_value.index, num_value.value, num_value.format_code))
        self.__values = new_data

    @overload
    def clone(self) -> DmlChartRenderingData: ...
    @overload
    def clone(self, originalData: DmlChartValueCollection, /) -> DmlChartRenderingData: ...
    def clone(self, originalData: DmlChartValueCollection = ..., /) -> DmlChartRenderingData:
        if originalData is ...:
            return self.clone(self.__original_values.clone())
        lhs = copy.copy(self)
        lhs.__original_values = originalData
        if self.__values is not None:
            lhs.__values = self.__values.clone()
        return lhs

    def fill_with_dummy_values(self) -> None:
        self.prepare_for_modification()
        self.values.fill_with_dummy_values()

    @property
    def format_code(self) -> str:
        if not stringutil.has_chars(self.__format_code):
            self.__format_code = dmlchartformatcodevalidator.validate_format_code(self.__original_values.format_code)
        return self.__format_code

    def get_dummy_date(self, index: int) -> DmlChartValue:
        first_index = self.get_first_not_null_index()
        last_index = self.get_last_not_null_index()
        if first_index < 0 or last_index < 0 or first_index == last_index:
            return None
        first_value = self.values[first_index]
        last_value = self.values[last_index]
        step = _float_div(last_value.value - first_value.value, last_index - first_index)
        val = first_value.value + (index - first_index) * step
        return DmlChartDummyValue(index, val)

    def get_enumerator(self) -> Iterator[DmlChartValue]:
        return self.values.get_enumerator()

    def get_first_not_null_index(self) -> int:
        i = 0
        while i <= self.last_non_empty_value_index:
            if not DmlChartValue.is_null_or_na_n(self.values[i]):
                return i
            i += 1
        return -1

    def get_first_not_null_value(self) -> DmlChartValue:
        first_index = self.get_first_not_null_index()
        return None if first_index < 0 else self.values[first_index]

    def get_last_not_null_index(self) -> int:
        i = self.last_non_empty_value_index
        while i >= 0:
            if not DmlChartValue.is_null_or_na_n(self.values[i]):
                return i
            i -= 1
        return -1

    def get_original_value(self, index: int) -> DmlChartValue:
        return DmlChartRenderingData.get_value(self.__original_values, index)

    def get_percent_value(self, index: int, format: str) -> float:
        if self.__percentages is None:
            self.init_percentages(format)
        if index >= len(self.__percentages):
            return 0.0
        if index < 0:
            raise IndexOutOfRangeException()
        return self.__percentages[index]

    @staticmethod
    def get_precision(format: str) -> int:
        count_percent_symbol = 0
        separator = formatterpal.get_decimal_separator_current()
        base_value_for_precision_calculation = 1 / 3
        formatted_value = formatterpal.double_to_str(base_value_for_precision_calculation, format)
        double_value = StringBuilder()
        for chr_ in formatted_value:
            if chr_ == "%":
                count_percent_symbol += 1
            if unicodedata.category(chr_) == "Nd" or chr_ == separator:
                double_value.append(chr_)
        formatted_value = double_value.to_string()
        precision = count_percent_symbol * 2
        separator_index = formatted_value.find(separator)
        if separator_index > 0:
            precision += len(formatted_value) - (separator_index + 1)
        return min(precision, 15)

    def get_round_date_step(self) -> int:
        step = self.get_ticks_step()
        if self.mid_point_round(step, _TICKS_PER_DAY) > 0:
            return _TICKS_PER_DAY
        if self.mid_point_round(step, _TICKS_PER_HOUR) > 0:
            return _TICKS_PER_HOUR
        if self.mid_point_round(step, _TICKS_PER_MINUTE) > 0:
            return _TICKS_PER_MINUTE
        if self.mid_point_round(step, _TICKS_PER_SECOND) > 0:
            return _TICKS_PER_SECOND
        return step

    def get_string_date(self, value: float, formatCode: str) -> str:
        if value < 0:
            return ""
        is_time = dmlchartformatcodevalidator.is_time_format(formatCode)
        date = get_date_from_double(value)
        round_date_step = 0 if is_time else self.get_round_date_step()
        if round_date_step != 0:
            round_date = _from_ticks(self.mid_point_round(_ticks_of(date), round_date_step) * round_date_step)
        else:
            round_date = date
        from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil
        return dmlchartrenderingutil.get_string_date(round_date, formatCode)

    def get_string_value(self, value: DmlChartNumValue, formatCode: str, isSourceLinked: bool) -> DmlChartStrValue:
        from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil
        actual_format = dmlchartformatcodevalidator.get_format_code(formatCode, isSourceLinked, value.format_code, self.__format_code)
        is_date_format_value = (
            self.is_correct_ms_word_date(value.value)
            and (value.is_date or dmlchartformatcodevalidator.is_date_format(actual_format))
            and not dmlchartformatcodevalidator.is_general_format_code(actual_format)
        )
        if is_date_format_value and value.value_type != DmlChartValueType.None_ and not value.is_na_n:
            str_value = self.get_string_date(value.value, actual_format)
        elif not dmlchartformatcodevalidator.is_general_format_code(actual_format) and not math.isnan(value.value):
            str_value = dmlchartrenderingutil.double_to_string(value.value, actual_format)
        else:
            str_value = value.string_value
        return DmlChartStrValue(value.index, str_value)

    def get_sum(self) -> float:
        total = 0.0
        for val in self.values.get_enumerator():
            total += abs(0.0 if DmlChartValue.is_null_or_na_n(val) else val.value)
        return total

    def get_ticks_step(self) -> int:
        min_value = sys.float_info.max
        max_value = -sys.float_info.max
        for value in self.values.get_enumerator():
            if value.is_na_n:
                continue
            min_value = min(min_value, value.value)
            max_value = max(max_value, value.value)
        step = _float_div(max_value - min_value, self.last_non_empty_value_index + 1)
        return (_oa_date_millis(step) - _oa_date_millis(0.0)) * _TICKS_PER_MILLISECOND

    @overload
    def get_value(self, index: int, /) -> DmlChartValue: ...
    @overload
    def get_value(data: DmlChartValueCollection, index: int, /) -> DmlChartValue: ...
    def get_value(self, index: int | DmlChartValueCollection, index_2: int = ..., /) -> DmlChartValue:
        if isinstance(self, DmlChartRenderingData):
            data = self.values
        else:
            data = self
        position = index
        if data is None:
            return DmlChartStrValue(position, str(position + 1))
        value = data[position]
        if value is None and (data.value_type == DmlChartValueType.String or data.value_type == DmlChartValueType.MultiLvlString):
            return DmlChartDummyValue(position, float(position + 1))
        return value

    @property
    def has_non_empty_values(self) -> bool:
        return self.values.has_non_empty_values

    def init_percentages(self, format: str) -> None:
        count = self.value_count
        self.__percentages = [0.0] * count
        positive_diffs: list[DmlChartDummyValue | None] = [None] * count
        negative_diffs: list[DmlChartDummyValue | None] = [None] * count
        total = self.get_sum()
        percentage_sum = 0.0
        precision = self.get_precision(format)
        for i in range(count):
            val = self.get_value(i)
            factor = 1.0 if mathutil.are_equal(1.0, total) else _float_div(1.0, total)
            fraction_value = 0.0 if DmlChartValue.is_null_or_na_n(val) else val.value * factor
            self.__percentages[i] = fraction_value
            percent_value = _round_away_from_zero(fraction_value, precision)
            diff = percent_value - fraction_value
            percentage_sum += abs(percent_value)
            if mathutil.is_zero(diff):
                continue
            used_diffs = positive_diffs if diff > 0 else negative_diffs
            used_diffs[i] = DmlChartDummyValue(i, doublepal.trim(abs(diff), 15))
        delta = 1.0 - percentage_sum
        delta_abs = abs(delta)
        if mathutil.is_zero(delta):
            return
        if delta_abs * 100 < 1 or not dmlchartformatcodevalidator.is_percent_format(format):
            return
        addition = (1 / math.pow(10, precision)) * _float_div(delta, delta_abs)
        diffs = negative_diffs if addition > 0 else positive_diffs
        number_of_nulls = self.move_null_elements(diffs)
        diffs[number_of_nulls:] = sorted(diffs[number_of_nulls:], key=lambda d: d.value)
        interations = doublepal.round_to_int_up(delta_abs * 100)
        for i in range(interations):
            index = len(diffs) - (i + 1)
            if index < 0:
                raise IndexOutOfRangeException()
            diff_val = diffs[index]
            self.__percentages[diff_val.index] += addition

    @staticmethod
    def is_correct_ms_word_date(value: float) -> bool:
        min_date_value = 0
        max_date_value = 2958466
        return value >= min_date_value and value < max_date_value

    @property
    def is_date(self) -> bool:
        val = self.get_first_not_null_value()
        return val is not None and val.is_date

    @property
    def is_replaced_by_date(self) -> bool:
        return self.__is_replaced_by_date

    @is_replaced_by_date.setter
    def is_replaced_by_date(self, value: bool) -> None:
        self.__is_replaced_by_date = value

    @property
    def last_non_empty_value_index(self) -> int:
        return self.values.last_non_empty_value_index

    @staticmethod
    def mid_point_round(src: int, round: int) -> int:
        return _int_div(src + _int_div(round, 2) + 1, round)

    @staticmethod
    def move_null_elements(array: list[DmlChartDummyValue]) -> int:
        null_count = 0
        for i in range(len(array)):
            if array[i] is None:
                array[i] = array[null_count]
                array[null_count] = None
                null_count += 1
        return null_count

    @property
    def non_empty_value_count(self) -> int:
        return self.values.non_empty_value_count

    def prepare_for_modification(self) -> None:
        if self.__values is None:
            self.__values = self.__original_values.clone()

    def reset_type_to_string(self, axisFormatCode: str, isSourceLinked: bool) -> None:
        if self.value_type != DmlChartValueType.Numeric and self.value_type != DmlChartValueType.MultiLvlNumeric:
            return
        self.change_collection_values(self.values, DmlChartValueType.String, axisFormatCode, isSourceLinked)

    def to_array(self) -> list[DmlChartValue]:
        values: list[DmlChartValue] = []
        for i in range(self.value_count):
            val = self.get_value(i)
            if val is None:
                continue
            values.append(val)
        return values

    @property
    def value_count(self) -> int:
        return self.values.value_count

    @value_count.setter
    def value_count(self, value: int) -> None:
        self.prepare_for_modification()
        self.values.value_count = value

    @property
    def value_type(self) -> DmlChartValueType:
        return self.values.value_type

    @property
    def values(self) -> DmlChartValueCollection:
        return self.__values if self.__values is not None else self.__original_values