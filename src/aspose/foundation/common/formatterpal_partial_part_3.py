from __future__ import annotations
import math

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')


def _math_round(value: float, digits: int, away_from_zero: bool = False) -> float:
    # Math.Round(double, int[, MidpointRounding]) as .NET computes it: scale by 10**digits,
    # round, unscale. A value of 1e16 or more, and NaN, come back unchanged.
    if digits < 0 or digits > 15:
        raise ValueError("Rounding digits must be between 0 and 15, inclusive. (Parameter 'digits')")
    if not abs(value) < 1e16:
        return value
    power10 = float(10 ** digits)
    scaled = value * power10
    if away_from_zero:
        t = scaled + math.copysign(0.49999999999999994, scaled)
        rounded = math.copysign(float(math.trunc(t)), t)
    else:
        rounded = math.copysign(float(round(scaled)), scaled)
    return rounded / power10


def double_to_exponential(val: float) -> str:
    return remove_zero_sign(NumberFormatting.double(val, "0.#E+0", CultureInfo.invariant_culture))


def double_to_str_2_decimals(val: float) -> str:
    return double_to_str_n_decimals(val, 2)


def double_to_str_9_decimals(val: float) -> str:
    return double_to_str_n_decimals(val, 9)


def double_to_str_n_decimals(val: float, n: int) -> str:
    val = _math_round(val, n)
    from aspose.foundation.common import formatterpal
    return remove_zero_sign(NumberFormatting.double(val, formatterpal.__formats[n], CultureInfo.invariant_culture))


def ensure_digit_placeholder_before_group_separator(value: float, format: str) -> str:
    if abs(value) < 1000:
        return format
    format_builder = StringBuilder(format)  # UTF-16 units, as C# counts them
    changed = False
    is_digit_placeholder_met = False
    is_in_literal = False
    i = 0
    while i < format_builder.length:
        c = format_builder[i]
        if c in ('0', '#', 'x'):
            if not is_in_literal:
                is_digit_placeholder_met = True
        elif c == ',':
            if not is_digit_placeholder_met:
                format_builder.insert(i, '#')
                changed = True
                is_digit_placeholder_met = True
                i += 1
        elif c == ';':
            is_digit_placeholder_met = False
        elif c == "'":
            is_in_literal = not is_in_literal
        i += 1
    return format_builder.to_string() if changed else format


def float_as_double_to_str_8_decimals(val: float) -> str:
    return float_as_double_to_str_n_decimals(val, 8)


def float_as_double_to_str_9_decimals(val: float) -> str:
    return float_as_double_to_str_n_decimals(val, 9)


def float_as_double_to_str_n_decimals(val: float, n: int) -> str:
    from aspose.foundation.common import formatterpal
    return remove_zero_sign(NumberFormatting.double(float(val), formatterpal.__formats[n], CultureInfo.invariant_culture))


def float_to_str(val: float) -> str:
    return remove_zero_sign(NumberFormatting.single(val, None, CultureInfo.invariant_culture))


def float_to_str_8_decimals(val: float) -> str:
    return float_to_str_n_decimals(val, 8)


def float_to_str_9_decimals(val: float) -> str:
    return float_to_str_n_decimals(val, 9)


def float_to_str_n_decimals(val: float, n: int) -> str:
    from aspose.foundation.common import formatterpal
    return remove_zero_sign(NumberFormatting.single(val, formatterpal.__formats[n], CultureInfo.invariant_culture))


def number_to_str_ms_word_with_no_format(value: float, isCurrency: bool, isUsesGroupSeparator: bool, numberOfDigitsAfterDecimalpoint: int, isUsesNegativeParentheses: bool) -> str:
    # WORDSNET-10143: Math.Round throws for more than 15 digits, so the rounding is capped at 15.
    max_rounding_digits = 15
    value = _math_round(value, max_rounding_digits if numberOfDigitsAfterDecimalpoint > max_rounding_digits else numberOfDigitsAfterDecimalpoint, True)
    if isCurrency:
        format = "c"
        if numberOfDigitsAfterDecimalpoint > CultureInfo.current_culture.number_format.currency_decimal_digits:
            format += NumberFormatting.int32(numberOfDigitsAfterDecimalpoint, None, None)
    else:
        format_builder = StringBuilder("#,##0." if isUsesGroupSeparator else "0.")
        for i in range(numberOfDigitsAfterDecimalpoint):
            # (int)value == 0: NaN gives 0, and a truncation to 0 is exactly -1 < value < 1.
            if i == 0 and (math.isnan(value) or -1.0 < value < 1.0):
                format_builder.append('0')
            else:
                format_builder.append('#')
        format = format_builder.to_string()
    use_negative_parentheses = isUsesNegativeParentheses and value < 0
    if use_negative_parentheses:
        value = -value
    result = remove_zero_sign(NumberFormatting.double(value, format, CultureInfo.current_culture))
    if use_negative_parentheses:
        result = "(" + result + ")"
    if isCurrency and not isUsesGroupSeparator:
        result = result.replace(CultureInfo.current_culture.number_format.currency_group_separator, "")
    return result


def remove_zero_sign(numString: str) -> str:
    # WORDSNET-27702 An empty string appears to be a valid argument.
    if len(numString) > 0 and numString[0] == '-':
        for c in numString[1:]:
            # char.IsDigit works on UTF-16 units: a character outside the BMP is two units, not digits.
            if ord(c) <= 0xFFFF and c.isdecimal() and c != '0':
                return numString
        return numString[1:]
    return numString


def try_parse_u_int(s: str) -> int:
    ok, temp = NumberParsing.try_parse_uint32(s, NumberStyles.Integer, CultureInfo.invariant_culture)
    return temp if ok else 2147483648  # unchecked((uint)int.MinValue)