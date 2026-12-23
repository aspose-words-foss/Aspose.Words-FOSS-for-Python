from __future__ import annotations
from typing import overload

from dotnet.exceptions import ArgumentNullException, FormatException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')


def bool_to_true_false_lower(val: bool) -> str:
    return "true" if val else "false"


@overload
def double_to_str(val: float, /) -> str: ...
@overload
def double_to_str(val: float, format: str, ci: CultureInfo, /) -> str: ...
@overload
def double_to_str(value: float, format: str, /) -> str: ...
def double_to_str(val: float, format: str = ..., ci: CultureInfo = ..., /) -> str:
    # formatterpal_mod loads after this part, so remove_zero_sign is imported when the function runs.
    from aspose.foundation.common.formatterpal import remove_zero_sign

    if format is ...:
        return remove_zero_sign(NumberFormatting.double(val, "G15", CultureInfo.invariant_culture))
    if ci is ...:
        ci = CultureInfo.current_culture
    return remove_zero_sign(NumberFormatting.double(val, format, ci))


def double_to_str_11_hashes_e_zero(val: float) -> str:
    # formatterpal_mod loads after this part, so remove_zero_sign is imported when the function runs.
    from aspose.foundation.common.formatterpal import remove_zero_sign

    return remove_zero_sign(NumberFormatting.double(val, "###########e0", CultureInfo.invariant_culture))


def double_to_str_current_culture(val: float) -> str:
    # formatterpal_mod loads after this part, so remove_zero_sign is imported when the function runs.
    from aspose.foundation.common.formatterpal import remove_zero_sign

    return remove_zero_sign(NumberFormatting.double(val, None, CultureInfo.current_culture))


def double_to_str_roundtrip(val: float) -> str:
    # The "R" format of .NET Core 3.0 and later: G15 when it reads back to the same double, else G17.
    g15_str = NumberFormatting.double(val, "G15", CultureInfo.invariant_culture)
    roundtrip = NumberParsing.parse_double(
        g15_str, NumberStyles.Float | NumberStyles.AllowThousands, CultureInfo.invariant_culture
    )
    if val == roundtrip:
        return g15_str
    return NumberFormatting.double(val, "G17", CultureInfo.invariant_culture)


def int_64_to_str_x(val: int) -> str:
    return NumberFormatting.int64(val, "X", CultureInfo.invariant_culture)


def int_64_to_str_x_8(val: int) -> str:
    return NumberFormatting.int64(val, "X8", CultureInfo.invariant_culture)


@overload
def int_to_str(val: int, /) -> str: ...
@overload
def int_to_str(val: int, precision: int, /) -> str: ...
def int_to_str(val: int, precision: int = ..., /) -> str:
    if precision is ...:
        # The int and long overloads of IntToStr are one here; int64 holds both.
        return NumberFormatting.int64(val, None, CultureInfo.invariant_culture)
    format_specifier = "D" + int_to_str(precision)
    return NumberFormatting.int32(val, format_specifier, CultureInfo.invariant_culture)


def int_to_str_current_culture(val: int) -> str:
    return NumberFormatting.int32(val, None, CultureInfo.invariant_culture)


def int_to_str_d_10(val: int) -> str:
    return NumberFormatting.int32(val, "D10", CultureInfo.invariant_culture)


def int_to_str_d_2(val: int) -> str:
    return NumberFormatting.int64(val, "D2", CultureInfo.invariant_culture)


def int_to_str_d_3(val: int) -> str:
    return NumberFormatting.int64(val, "D3", CultureInfo.invariant_culture)


def int_to_str_d_4(val: int) -> str:
    return NumberFormatting.int64(val, "D4", CultureInfo.invariant_culture)


def int_to_str_d_5(val: int) -> str:
    return NumberFormatting.int64(val, "D5", CultureInfo.invariant_culture)


def int_to_str_no_zero(val: int) -> str:
    return "" if val == 0 else int_to_str(val)


@overload
def int_to_str_x(val: int, /) -> str: ...
@overload
def int_to_str_x(val: int, precision: int, useLowerCaseLetters: bool, /) -> str: ...
def int_to_str_x(val: int, precision: int = ..., useLowerCaseLetters: bool = ..., /) -> str:
    if precision is ...:
        return NumberFormatting.int32(val, "X", CultureInfo.invariant_culture)
    format_specifier = "x" if useLowerCaseLetters else "X"
    if precision > 0:
        format_specifier += int_to_str(precision)
    return NumberFormatting.int32(val, format_specifier, CultureInfo.invariant_culture)


def int_to_str_x_2(val: int) -> str:
    return NumberFormatting.int32(val, "X2", CultureInfo.invariant_culture)


def int_to_str_x_2_lower(val: int) -> str:
    return NumberFormatting.int32(val, "x2", CultureInfo.invariant_culture)


def int_to_str_x_4(val: int) -> str:
    return NumberFormatting.int32(val, "X4", CultureInfo.invariant_culture)


def int_to_str_x_6(val: int) -> str:
    return NumberFormatting.int32(val, "X6", CultureInfo.invariant_culture)


def int_to_str_x_8(val: int) -> str:
    return NumberFormatting.int32(val, "X8", CultureInfo.invariant_culture)


def int_to_str_x_lower(val: int) -> str:
    return NumberFormatting.int32(val, "x", CultureInfo.invariant_culture)


def int_to_xml(value: int) -> str:
    return int_to_str(value)


def is_bool_true_false(val: str) -> bool:
    try:
        parse_bool_true_false(val)
    except (ArgumentNullException, FormatException):
        return False
    return True


def parse_bool_true_false(val: str) -> bool:
    # bool.Parse: trims char.IsWhiteSpace characters and NUL at both ends, then "true" or "false" in any case.
    if val is None:
        raise ArgumentNullException("value")
    text = val.strip(
        "\t\n\x0b\x0c\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005"
        "\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000\x00"
    )
    if text.isascii():
        lowered = text.lower()
        if lowered == "true":
            return True
        if lowered == "false":
            return False
    raise FormatException(f"String '{val}' was not recognized as a valid Boolean.")