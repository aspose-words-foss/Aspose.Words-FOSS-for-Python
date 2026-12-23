from __future__ import annotations
import math
from typing import overload

from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator import is_date_format
    from aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator import is_general_format_code
    from aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator import validate_format_code
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import get_date_from_double
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    is_date_format = _lazy_import(globals(), 'is_date_format', 'aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator', 'is_date_format')
    is_general_format_code = _lazy_import(globals(), 'is_general_format_code', 'aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator', 'is_general_format_code')
    validate_format_code = _lazy_import(globals(), 'validate_format_code', 'aspose.words_foss.model.drawing.charts.dmlchartformatcodevalidator', 'validate_format_code')
    get_date_from_double = _lazy_import(globals(), 'get_date_from_double', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'get_date_from_double')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


def _double_divide(dividend: float, divisor: float) -> float:
    # C# double division: a zero divisor gives an infinity or NaN, never an error.
    if divisor == 0.0:
        if math.isnan(dividend) or dividend == 0.0:
            return math.nan
        return math.copysign(math.inf, dividend) * math.copysign(1.0, divisor)
    return dividend / divisor


class DmlChartNumValue(DmlChartValue):
    @overload
    def __init__(self, index: int, value: float, /) -> None: ...
    @overload
    def __init__(self, index: int, value: float, formatCode: str, /) -> None: ...
    @overload
    def __init__(self, index: int, value: float, formatCode: str, displayUnit: float, /) -> None: ...
    def __init__(self, index: int, value: float, formatCode: str = ..., displayUnit: float = ..., /) -> None:
        if formatCode is ...:
            formatCode = None
        if displayUnit is ...:
            displayUnit = 1.0
        self.__format_code = None
        self.__source_format_code = None
        self.__string_value = ''
        self.__is_date = NullableBool.NotDefined
        super().__init__(index, DmlChartValueType.Numeric)
        self.__value = value
        self.source_format_code = formatCode
        self.__display_unit = displayUnit

    @property
    def display_unit_value(self) -> float:
        return _double_divide(self.__value, self.__display_unit)

    @property
    def format_code(self) -> str:
        return self.__format_code

    @format_code.setter
    def format_code(self, value: str) -> None:
        self.__format_code = validate_format_code(value)
        self.__is_date = NullableBool.NotDefined

    @property
    def is_date(self) -> bool:
        if self.__is_date == NullableBool.NotDefined:
            format_code = self.format_code
            if not stringutil.has_chars(format_code) and self.collection is not None:
                format_code = self.collection.format_code
            self.__is_date = (
                NullableBool.True_ if is_date_format(format_code) else NullableBool.False_
            )
        return self.__is_date == NullableBool.True_

    def set_display_unit(self, displayUnit: float) -> None:
        self.__display_unit = displayUnit

    @property
    def source_format_code(self) -> str:
        return self.__source_format_code

    @source_format_code.setter
    def source_format_code(self, value: str) -> None:
        self.__source_format_code = value
        self.format_code = self.__source_format_code

    @property
    def string_value(self) -> str:
        if not self.__string_value:
            self.__string_value = DmlChartNumValue.value_to_string(
                self.__value, self.__display_unit, self.__format_code
            )
        return self.__string_value

    @staticmethod
    def to_date_string(value: float, formatCode: str) -> str:
        # If the DmlChartNumValue is a date and less than 0, MS Word do not display the string value.
        if value < 0:
            return ''

        date = get_date_from_double(value)

        # If format code is not specified lets use standard one.
        if is_general_format_code(formatCode):
            formatCode = formatterpal.get_short_date_pattern_current()

        from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil
        return dmlchartrenderingutil.get_string_date(date, formatCode)

    @property
    def value(self) -> float:
        return self.__value

    @staticmethod
    def value_to_string(value: float, displayUnit: float, formatCode: str) -> str:
        if math.isnan(value):
            return DmlChartValue.NanStringValue

        display_value = _double_divide(value, displayUnit)

        # FormatterPal needed for java since ordinal double format has too big precision in java.
        # Special processing for "general" format is required.
        from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil
        if is_general_format_code(formatCode):
            return dmlchartrenderingutil.get_general_format_string_value(display_value)
        if is_date_format(formatCode):
            return DmlChartNumValue.to_date_string(value, formatCode)
        return dmlchartrenderingutil.double_to_string(display_value, formatCode)