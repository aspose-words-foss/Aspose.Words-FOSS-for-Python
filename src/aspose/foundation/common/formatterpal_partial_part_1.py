from __future__ import annotations
import datetime
import math
from typing import overload

from aspose.foundation import _fast_paths
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.common.nullableint32 import NullableInt32
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeParse
    from dotnet.globalization import DateTimeStyles
    from dotnet.globalization import IFormatProvider
    from dotnet.globalization import NumberFormatInfo
    from dotnet.globalization import NumberFormatting
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    NullableInt32 = _lazy_import(globals(), 'NullableInt32', 'aspose.foundation.common.nullableint32', 'NullableInt32')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeParse = _lazy_import(globals(), 'DateTimeParse', 'dotnet.globalization', 'DateTimeParse')
    DateTimeStyles = _lazy_import(globals(), 'DateTimeStyles', 'dotnet.globalization', 'DateTimeStyles')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization', 'NumberFormatInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')


def get_number_group_size_current() -> int:
    sizes = NumberFormatInfo.current_info.number_group_sizes
    return sizes[0] if len(sizes) > 0 else 0


def is_positive_integer_or_zero(value: str) -> bool:
    ok, _ = NumberParsing.try_parse_double(value, NumberStyles.None_, CultureInfo.invariant_culture)
    return ok


def long_to_xml(val: int) -> str:
    return NumberFormatting.int64(val, None, CultureInfo.invariant_culture)


def parse_double(val: str) -> float:
    result = try_parse_double_invariant(val)
    return 0.0 if math.isnan(result) else result


def parse_double_float_precision(val: str) -> float:
    return parse_double(val)


def parse_hex(val: str) -> int:
    return NumberParsing.parse_int32(val, NumberStyles.HexNumber, CultureInfo.invariant_culture)


def parse_hex_64(val: str) -> int:
    return NumberParsing.parse_int64(val, NumberStyles.HexNumber, CultureInfo.invariant_culture)


def parse_int(val: str) -> int:
    return NumberParsing.parse_int32(val, NumberStyles.Integer, CultureInfo.invariant_culture)


def parse_int_64(val: str) -> int:
    return NumberParsing.parse_int64(val, NumberStyles.Integer, CultureInfo.invariant_culture)


def parse_nullable_int(s: str) -> NullableInt32:
    ok, value = NumberParsing.try_parse_int32(s, NumberStyles.Integer, CultureInfo.invariant_culture)
    return NullableInt32(value) if ok else NullableInt32.Null


def try_parse_currency_current(s: str) -> float:
    ok, result = NumberParsing.try_parse_double(s, NumberStyles.Currency, CultureInfo.current_culture)
    return result if ok else math.nan


def try_parse_date_time_offset(s: str, provider: IFormatProvider) -> datetime.datetime:
    ok, result = DateTimeParse.try_parse_offset(s, provider, DateTimeStyles.None_)
    # DateTimeOffset.MinValue: 0001-01-01 00:00:00 +00:00
    return result if ok else datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)


@overload
def try_parse_double_current(s: str, /) -> float: ...
@overload
def try_parse_double_current(s: str, allowThousands: bool, /) -> float: ...
def try_parse_double_current(s: str, allowThousands: bool = ..., /) -> float:
    style = NumberStyles.Float
    if allowThousands is not ... and allowThousands:
        style |= NumberStyles.AllowThousands
    ok, result = NumberParsing.try_parse_double(s, style, CultureInfo.current_culture)
    return result if ok else math.nan


@overload
def try_parse_double_invariant(s: str, /) -> float: ...
@overload
def try_parse_double_invariant(s: str, allowThousands: bool, /) -> float: ...
def try_parse_double_invariant(s: str, allowThousands: bool = ..., /) -> float:
    if _fast_paths.ENABLED and type(s) is str and _fast_paths.simple_number(s) is not None:
        return float(s)
    return _try_parse_double_invariant_port(s, allowThousands)

def _try_parse_double_invariant_port(s: str, allowThousands: bool = ..., /) -> float:
    style = NumberStyles.Float
    if allowThousands is not ... and allowThousands:
        style |= NumberStyles.AllowThousands
    ok, result = NumberParsing.try_parse_double(s, style, CultureInfo.invariant_culture)
    return result if ok else math.nan


def try_parse_float_invariant(s: str) -> float:
    ok, result = NumberParsing.try_parse_single(s, NumberStyles.Float, CultureInfo.invariant_culture)
    return result if ok else math.nan


def try_parse_hex(s: str) -> int:
    ok, result = NumberParsing.try_parse_int32(s, NumberStyles.HexNumber, CultureInfo.invariant_culture)
    return result if ok else -2147483648


def try_parse_int(s: str) -> int:
    value = parse_nullable_int(s)
    return value.get_value_or_default(-2147483648)


def try_parse_int_portion(s: str) -> int:
    value = -2147483648
    # Try get int from the longest portion of string. C# cuts one UTF-16 unit at a time;
    # a cut inside a surrogate pair never parses, so cutting by code point gives the same value.
    while len(s) > 0:
        value = try_parse_int(s)
        if value != -2147483648:
            break
        s = s[:-1]
    return value


def try_parse_long(s: str) -> int:
    ok, temp = NumberParsing.try_parse_int64(s, NumberStyles.Integer, CultureInfo.invariant_culture)
    return temp if ok else -9223372036854775808


def u_int_to_xml(val: int) -> str:
    return NumberFormatting.uint32(val, None, CultureInfo.invariant_culture)


def xml_to_int(val: str) -> int:
    return mathutil.cast_double_to_int(parse_double(val))


def xml_to_int_as_unsigned(val: str) -> int:
    return xml_to_int(val) & 0xFFFF


def xml_to_long(val: str) -> int:
    return NumberParsing.parse_int64(val, NumberStyles.Integer, NumberFormatInfo.current_info)


def xml_to_short_int(val: str) -> int:
    return mathutil.double_to_short(parse_double(val))


def xml_to_u_int(val: str) -> int:
    return NumberParsing.parse_uint32(val, NumberStyles.Integer, NumberFormatInfo.current_info)