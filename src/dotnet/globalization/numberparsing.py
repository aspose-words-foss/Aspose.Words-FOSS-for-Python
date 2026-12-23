from __future__ import annotations
import struct


from dotnet.globalization import _numbers
from dotnet.globalization.numberstyles import NumberStyles
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import OverflowException
    from dotnet.globalization import _chars
    from dotnet.globalization import _collationordinal
    from dotnet.globalization.numberformatinfo import NumberFormatInfo
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    OverflowException = _lazy_import(globals(), 'OverflowException', 'dotnet.exceptions', 'OverflowException')
    _chars = _lazy_import(globals(), '_chars', 'dotnet.globalization', '_chars')
    _collationordinal = _lazy_import(globals(), '_collationordinal', 'dotnet.globalization', '_collationordinal')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization.numberformatinfo', 'NumberFormatInfo')

OK, FAILED, OVERFLOW = range(3)
SIGN, PARENS, DIGITS, NON_ZERO, DECIMAL, CURRENCY = 0x01, 0x02, 0x04, 0x08, 0x10, 0x20
INVALID_STYLES = ~0x7FF
LEADING_WHITE = int(NumberStyles.AllowLeadingWhite)
TRAILING_WHITE = int(NumberStyles.AllowTrailingWhite)
LEADING_SIGN = int(NumberStyles.AllowLeadingSign)
TRAILING_SIGN = int(NumberStyles.AllowTrailingSign)
PARENTHESES = int(NumberStyles.AllowParentheses)
DECIMAL_POINT = int(NumberStyles.AllowDecimalPoint)
THOUSANDS = int(NumberStyles.AllowThousands)
EXPONENT = int(NumberStyles.AllowExponent)
CURRENCY_SYMBOL = int(NumberStyles.AllowCurrencySymbol)
HEX_SPECIFIER = int(NumberStyles.AllowHexSpecifier)
BINARY_SPECIFIER = int(NumberStyles.AllowBinarySpecifier)
HEX_OR_BINARY = HEX_SPECIFIER | BINARY_SPECIFIER
INT_MAX = 2 ** 31 - 1
MAX_EXPONENT = 100_000_000
SPACE_REPLACING = ("\u00a0", "\u202f")
HYPHENS = ("\u2012", "\u207b", "\u208b", "\u2212", "\u2796", "\ufe63", "\uff0d")
HEX_DIGITS = frozenset("0123456789abcdefABCDEF")
BINARY_DIGITS = frozenset("01")
INVALID_NUMBER_STYLES = "An undefined NumberStyles value is being used."
INVALID_HEX_BINARY_STYLE = ("With the AllowHexSpecifier or AllowBinarySpecifier bit set in the enum bit field, the "
                            "only other valid bits that can be combined into the enum value must be AllowLeadingWhite "
                            "and AllowTrailingWhite.")
HEX_BINARY_NOT_SUPPORTED = ("The number styles AllowHexSpecifier and AllowBinarySpecifier are not supported on "
                            "floating point data types.")
INVALID_STRING = "The input string '{0}' was not in a correct format."
INTEGER_STYLE = NumberStyles.Integer
FLOAT_STYLE = NumberStyles.Float | NumberStyles.AllowThousands


class _Integer:

    def __init__(self, bits, signed, max_digits, overflow):
        self.bits = bits
        self.signed = signed
        self.max_digits = max_digits
        self.max_hex_digits = bits // 4
        self.max_value = (1 << (bits - 1)) - 1 if signed else (1 << bits) - 1
        self.overflow = overflow


class _Float:

    def __init__(self, kind, min_decimal_exponent, max_decimal_exponent, pack, nan):
        self.kind = kind
        self.min_decimal_exponent = min_decimal_exponent
        self.max_decimal_exponent = max_decimal_exponent
        self.pack = pack
        self.nan = self.value(nan)
        self.infinity = self.value(((2 * kind.bias + 1) << kind.mantissa_bits))

    def value(self, bits):
        return struct.unpack("<" + self.pack[1], struct.pack("<" + self.pack[0], bits))[0]


INT32 = _Integer(32, True, 10, "Value was either too large or too small for an Int32.")
UINT32 = _Integer(32, False, 10, "Value was either too large or too small for a UInt32.")
INT64 = _Integer(64, True, 19, "Value was either too large or too small for an Int64.")
DOUBLE = _Float(_numbers.DOUBLE, -324, 309, "Qd", 0xFFF8000000000000)
SINGLE = _Float(_numbers.SINGLE, -45, 39, "If", 0xFFC00000)


class _Number:

    def __init__(self, integer, capacity):
        self.integer = integer
        self.capacity = capacity
        self.digits = []
        self.digits_count = 0
        self.scale = 0
        self.is_negative = False
        self.has_non_zero_tail = False


def _is_white(ch):
    return ch == " " or "\t" <= ch <= "\r"


def _is_digit(ch):
    return "0" <= ch <= "9"


def _at(s, p):
    return s[p] if p < len(s) else "\0"


def _trailing_zeros(s, index):
    return not s[index:].strip("\0")


def _has_invariant_signs(info):
    return info.positive_sign == "+" and info.negative_sign == "-"


def _allow_hyphen(info):
    sign = info.negative_sign
    return len(sign) == 1 and sign in HYPHENS


def _match(s, p, value):
    end = value.find("\0")
    if end >= 0:
        value = value[:end]
    end = p + len(value)
    if not value or end > len(s):
        return -1
    if s.startswith(value, p):
        return end
    for i, ch in enumerate(value):
        cp = s[p + i]
        if cp != ch and not (cp == " " and ch in SPACE_REPLACING):
            return -1
    return end


def _match_negative(s, p, info):
    end = _match(s, p, info.negative_sign)
    if end < 0 and _allow_hyphen(info) and p < len(s) and s[p] == "-":
        end = p + 1
    return end


def _sign(s, p, info, number):
    end = _match(s, p, info.positive_sign)
    if end >= 0:
        return end
    end = _match_negative(s, p, info)
    if end >= 0:
        number.is_negative = True
    return end


def _separator(s, p, own, number_own, currency, state):
    end = _match(s, p, own)
    if end < 0 and currency and not state & CURRENCY:
        end = _match(s, p, number_own)
    return end


def _parse_number(s, styles, number, info):
    if styles & CURRENCY_SYMBOL:
        symbol = info.currency_symbol
        decimal = info.currency_decimal_separator
        group = info.currency_group_separator
        currency = True
    else:
        symbol = ""
        decimal = info.number_decimal_separator
        group = info.number_group_separator
        currency = False
    state = 0
    p = 0
    ch = _at(s, p)
    while True:
        if (not _is_white(ch) or not styles & LEADING_WHITE
                or (state & SIGN and not state & CURRENCY and info.number_negative_pattern != 2)):
            end = _sign(s, p, info, number) if styles & LEADING_SIGN and not state & SIGN else -1
            if end >= 0:
                state |= SIGN
                p = end - 1
            elif ch == "(" and styles & PARENTHESES and not state & SIGN:
                state |= SIGN | PARENS
                number.is_negative = True
            elif symbol and (end := _match(s, p, symbol)) >= 0:
                state |= CURRENCY
                symbol = ""
                p = end - 1
            else:
                break
        p += 1
        ch = _at(s, p)
    count = 0
    last = 0
    zeros = 0
    while True:
        if _is_digit(ch):
            state |= DIGITS
            if ch != "0" or state & NON_ZERO:
                if count < number.capacity:
                    number.digits.append(ch)
                    if ch != "0" or not number.integer:
                        last = count + 1
                    zeros = zeros + 1 if ch == "0" else 0
                elif ch != "0":
                    number.has_non_zero_tail = True
                if not state & DECIMAL:
                    number.scale += 1
                count += 1
                state |= NON_ZERO
            elif state & DECIMAL:
                number.scale -= 1
        elif (styles & DECIMAL_POINT and not state & DECIMAL
              and (end := _separator(s, p, decimal, info.number_decimal_separator, currency, state)) >= 0):
            state |= DECIMAL
            p = end - 1
        elif (styles & THOUSANDS and state & DIGITS and not state & DECIMAL
              and (end := _separator(s, p, group, info.number_group_separator, currency, state)) >= 0):
            p = end - 1
        else:
            break
        p += 1
        ch = _at(s, p)
    number.digits_count = last
    if not state & DIGITS:
        return -1
    if (ch == "E" or ch == "e") and styles & EXPONENT:
        p, ch = _exponent(s, p, info, number)
    if not number.integer and not number.has_non_zero_tail:
        fraction = last - number.scale
        if fraction > 0:
            number.digits_count = last - min(zeros, fraction)
    while True:
        if not _is_white(ch) or not styles & TRAILING_WHITE:
            end = _sign(s, p, info, number) if styles & TRAILING_SIGN and not state & SIGN else -1
            if end >= 0:
                state |= SIGN
                p = end - 1
            elif ch == ")" and state & PARENS:
                state &= ~PARENS
            elif symbol and (end := _match(s, p, symbol)) >= 0:
                symbol = ""
                p = end - 1
            else:
                break
        p += 1
        ch = _at(s, p)
    if state & PARENS:
        return -1
    if not state & NON_ZERO:
        number.scale = 0
        if number.integer and not state & DECIMAL:
            number.is_negative = False
    return p


def _exponent(s, p, info, number):
    start = p
    p += 1
    negative = False
    end = _match(s, p, info.positive_sign)
    if end < 0:
        end = _match_negative(s, p, info)
        negative = end >= 0
    if end >= 0:
        p = end
    ch = _at(s, p)
    if not _is_digit(ch):
        return start, _at(s, start)
    exponent = 0
    while _is_digit(ch):
        if exponent >= MAX_EXPONENT:
            exponent = INT_MAX
            number.scale = 0
            while _is_digit(ch):
                p += 1
                ch = _at(s, p)
            break
        exponent = exponent * 10 + ord(ch) - 48
        p += 1
        ch = _at(s, p)
    number.scale += -exponent if negative else exponent
    return p, ch


def _string_to_number(s, styles, number, info):
    end = _parse_number(s, styles, number, info)
    return end >= 0 and (end >= len(s) or _trailing_zeros(s, end))


def _number_to_integer(number, kind):
    scale = number.scale
    if (scale > kind.max_digits or scale < number.digits_count or (not kind.signed and number.is_negative)
            or number.has_non_zero_tail):
        return None
    value = int("".join(number.digits[:number.digits_count]).ljust(scale, "0")) if scale else 0
    if value > kind.max_value + (1 if number.is_negative else 0):
        return None
    return -value if number.is_negative else value


def _skip_white(s, index):
    while index < len(s) and _is_white(s[index]):
        index += 1
    return index


def _tail(s, index, styles):
    if index >= len(s):
        return True
    if _is_white(s[index]):
        if not styles & TRAILING_WHITE:
            return False
        index = _skip_white(s, index)
    return _trailing_zeros(s, index)


def _leading(s, styles):
    if not s:
        return -1
    index = _skip_white(s, 0) if styles & LEADING_WHITE else 0
    return index if index < len(s) else -1


def _integer_style(s, styles, info, kind):
    index = _leading(s, styles)
    if index < 0:
        return FAILED, 0
    negative = False
    if styles & LEADING_SIGN:
        ch = s[index]
        if _has_invariant_signs(info):
            skip = 1 if ch == "-" or ch == "+" else 0
            negative = ch == "-"
        elif _allow_hyphen(info) and ch == "-":
            skip, negative = 1, True
        elif info.positive_sign and s.startswith(info.positive_sign, index):
            skip = len(info.positive_sign)
        elif info.negative_sign and s.startswith(info.negative_sign, index):
            skip, negative = len(info.negative_sign), True
        else:
            skip = 0
        index += skip
        if index >= len(s):
            return FAILED, 0
    if not _is_digit(s[index]):
        return FAILED, 0
    start = index
    while index < len(s) and _is_digit(s[index]):
        index += 1
    if not _tail(s, index, styles):
        return FAILED, 0
    digits = s[start:index].lstrip("0")
    if len(digits) > kind.max_digits:
        return OVERFLOW, 0
    value = int(digits) if digits else 0
    if value > kind.max_value + (1 if negative and kind.signed else 0) or value and negative and not kind.signed:
        return OVERFLOW, 0
    return OK, -value if negative else value


def _integer_radix(s, styles, kind, valid, radix, max_digits):
    index = _leading(s, styles)
    if index < 0 or s[index] not in valid:
        return FAILED, 0
    start = index
    while index < len(s) and s[index] in valid:
        index += 1
    if not _tail(s, index, styles):
        return FAILED, 0
    digits = s[start:index].lstrip("0")
    if len(digits) > max_digits:
        return OVERFLOW, 0
    value = int(digits, radix) if digits else 0
    if kind.signed and value > kind.max_value:
        value -= 1 << kind.bits
    return OK, value


def _try_integer(s, styles, info, kind):
    if not styles & ~int(INTEGER_STYLE):
        return _integer_style(s, styles, info, kind)
    if styles & HEX_SPECIFIER:
        return _integer_radix(s, styles, kind, HEX_DIGITS, 16, kind.max_hex_digits)
    if styles & BINARY_SPECIFIER:
        return _integer_radix(s, styles, kind, BINARY_DIGITS, 2, kind.bits)
    number = _Number(True, kind.max_digits)
    if not _string_to_number(s, styles, number, info):
        return FAILED, 0
    value = _number_to_integer(number, kind)
    return (OVERFLOW, 0) if value is None else (OK, value)


def _float_bits(mantissa, exponent, kind):
    p = kind.mantissa_bits
    if exponent >= 0:
        num, den = mantissa * 10 ** exponent, 1
    else:
        num, den = mantissa, 10 ** -exponent
    d = num.bit_length() - den.bit_length()
    log2 = d if (num >= den << d if d >= 0 else num << -d >= den) else d - 1
    q = max(log2 - p, 1 - kind.bias - p)
    a, b = (num, den << q) if q >= 0 else (num << -q, den)
    m, r = divmod(a, b)
    if 2 * r > b or 2 * r == b and m & 1:
        m += 1
    if m >> (p + 1):
        m >>= 1
        q += 1
    if m < 1 << p:
        return m
    field = q + p + kind.bias
    if field > 2 * kind.bias:
        return (2 * kind.bias + 1) << p
    return (field << p) | (m - (1 << p))


def _number_to_float(number, kind):
    if not number.digits_count or number.scale < kind.min_decimal_exponent:
        result = 0.0
    elif number.scale > kind.max_decimal_exponent:
        result = kind.infinity
    else:
        digits = "".join(number.digits[:number.digits_count])
        exponent = number.scale - number.digits_count
        if number.has_non_zero_tail:
            digits += "1"
            exponent -= 1
        result = kind.value(_float_bits(int(digits), exponent, kind.kind))
    return -result if number.is_negative else result


def _equals(a, b):
    return _collationordinal.compare_ignore_case(a, b) == 0


def _try_float(s, styles, info, kind):
    number = _Number(False, kind.kind.buffer_length - 1)
    if _string_to_number(s, styles, number, info):
        return True, _number_to_float(number, kind)
    trimmed = _chars.trim(s)
    if _equals(trimmed, info.positive_infinity_symbol):
        return True, kind.infinity
    if _equals(trimmed, info.negative_infinity_symbol):
        return True, -kind.infinity
    if _equals(trimmed, info.na_n_symbol):
        return True, kind.nan
    positive = info.positive_sign
    if _collationordinal.starts_with_ignore_case(trimmed, positive):
        rest = trimmed[len(positive):]
        if _equals(rest, info.positive_infinity_symbol):
            return True, kind.infinity
        if _equals(rest, info.na_n_symbol):
            return True, kind.nan
        return False, 0.0
    negative = info.negative_sign
    if _collationordinal.starts_with_ignore_case(trimmed, negative):
        if _equals(trimmed[len(negative):], info.na_n_symbol):
            return True, kind.nan
        if _allow_hyphen(info) and trimmed.startswith("-") and _equals(trimmed[1:], info.na_n_symbol):
            return True, kind.nan
    return False, 0.0


def _arguments(style, provider, default):
    if not isinstance(style, int):
        return default, provider if style is None else style
    return style, provider


def _validate_integer(style):
    style = int(style)
    if (style & (INVALID_STYLES | HEX_OR_BINARY) and style & ~int(NumberStyles.HexNumber)
            and style & ~int(NumberStyles.BinaryNumber)):
        raise ArgumentException(INVALID_NUMBER_STYLES if style & INVALID_STYLES else INVALID_HEX_BINARY_STYLE, "style")
    return style


def _validate_float(style):
    style = int(style)
    if style & (INVALID_STYLES | HEX_OR_BINARY):
        raise ArgumentException(INVALID_NUMBER_STYLES if style & INVALID_STYLES else HEX_BINARY_NOT_SUPPORTED, "style")
    return style


def _parse_integer(s, style, provider, kind):
    style, provider = _arguments(style, provider, INTEGER_STYLE)
    if s is None:
        raise ArgumentNullException("s")
    status, value = _try_integer(s, _validate_integer(style), NumberFormatInfo.get_instance(provider), kind)
    if status == FAILED:
        raise FormatException(INVALID_STRING.format(s))
    if status == OVERFLOW:
        raise OverflowException(kind.overflow)
    return value


def _try_parse_integer(s, style, provider, kind):
    style, provider = _arguments(style, provider, INTEGER_STYLE)
    style = _validate_integer(style)
    if s is None:
        return False, 0
    status, value = _try_integer(s, style, NumberFormatInfo.get_instance(provider), kind)
    return status == OK, value


def _parse_float(s, style, provider, kind):
    style, provider = _arguments(style, provider, FLOAT_STYLE)
    if s is None:
        raise ArgumentNullException("s")
    ok, value = _try_float(s, _validate_float(style), NumberFormatInfo.get_instance(provider), kind)
    if not ok:
        raise FormatException(INVALID_STRING.format(s))
    return value


def _try_parse_float(s, style, provider, kind):
    style, provider = _arguments(style, provider, FLOAT_STYLE)
    style = _validate_float(style)
    if s is None:
        return False, 0.0
    return _try_float(s, style, NumberFormatInfo.get_instance(provider), kind)


class NumberParsing:

    @staticmethod
    def parse_int32(s, style=INTEGER_STYLE, provider=None):
        return _parse_integer(s, style, provider, INT32)

    @staticmethod
    def try_parse_int32(s, style=INTEGER_STYLE, provider=None):
        return _try_parse_integer(s, style, provider, INT32)

    @staticmethod
    def parse_uint32(s, style=INTEGER_STYLE, provider=None):
        return _parse_integer(s, style, provider, UINT32)

    @staticmethod
    def try_parse_uint32(s, style=INTEGER_STYLE, provider=None):
        return _try_parse_integer(s, style, provider, UINT32)

    @staticmethod
    def parse_int64(s, style=INTEGER_STYLE, provider=None):
        return _parse_integer(s, style, provider, INT64)

    @staticmethod
    def try_parse_int64(s, style=INTEGER_STYLE, provider=None):
        return _try_parse_integer(s, style, provider, INT64)

    @staticmethod
    def parse_single(s, style=FLOAT_STYLE, provider=None):
        return _parse_float(s, style, provider, SINGLE)

    @staticmethod
    def try_parse_single(s, style=FLOAT_STYLE, provider=None):
        return _try_parse_float(s, style, provider, SINGLE)

    @staticmethod
    def parse_double(s, style=FLOAT_STYLE, provider=None):
        return _parse_float(s, style, provider, DOUBLE)

    @staticmethod
    def try_parse_double(s, style=FLOAT_STYLE, provider=None):
        return _try_parse_float(s, style, provider, DOUBLE)
