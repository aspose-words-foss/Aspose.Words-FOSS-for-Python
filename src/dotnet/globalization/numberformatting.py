from __future__ import annotations
import math


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import FormatException
    from dotnet.globalization import _numbers
    from dotnet.globalization.numberformatinfo import NumberFormatInfo
else:
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    _numbers = _lazy_import(globals(), '_numbers', 'dotnet.globalization', '_numbers')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization.numberformatinfo', 'NumberFormatInfo')

BAD_FORMAT = "Format specifier was invalid."
DEFAULT_EXPONENT_PRECISION = 6
PRECISION_LIMIT = 100_000_000
NO_DIGIT = 0x7FFFFFFF
MAX_EXPONENT_DIGITS = 10
POSITIVE_CURRENCY = ("$#", "#$", "$ #", "# $")
NEGATIVE_CURRENCY = ("($#)", "-$#", "$-#", "$#-", "(#$)", "-#$", "#-$", "#$-", "-# $", "-$ #", "# $-", "$ #-", "$ -#",
                     "#- $", "($ #)", "(# $)", "$- #")
POSITIVE_PERCENT = ("# %", "#%", "%#", "% #")
NEGATIVE_PERCENT = ("-# %", "-#%", "-%#", "%-#", "%#-", "#-%", "#%-", "-% #", "# %-", "% #-", "% -#", "#- %")
NEGATIVE_NUMBER = ("(#)", "-#", "- #", "#-", "# -")
INT32_BITS = 32
INT64_BITS = 64
PER_MILLE = "\u2030"


def _bad_format():
    return FormatException(BAD_FORMAT)


def _info(provider):
    return NumberFormatInfo.get_instance(provider)


def _parse_format_specifier(format):
    c = ""
    if format:
        c = format[0]
        if c.isascii() and c.isalpha():
            if len(format) == 1:
                return c, -1
            n, i = 0, 1
            while i < len(format) and "0" <= format[i] <= "9":
                if n >= PRECISION_LIMIT:
                    raise _bad_format()
                n = n * 10 + int(format[i])
                i += 1
            if i >= len(format) or format[i] == "\0":
                return c, n
    return ("G" if not format or c == "\0" else "\0"), -1


def _round_number(number, pos, correctly_rounded):
    dig = number.digits
    i = 0
    while i < pos and i < len(dig):
        i += 1
    if i == pos and _round_up(dig, i, correctly_rounded):
        while i > 0 and dig[i - 1] == "9":
            i -= 1
        if i > 0:
            dig[i - 1] = chr(ord(dig[i - 1]) + 1)
        else:
            number.scale += 1
            if dig:
                dig[0] = "1"
            else:
                dig.append("1")
            i = 1
    else:
        while i > 0 and dig[i - 1] == "0":
            i -= 1
    if i == 0:
        if number.kind != _numbers.FLOATING_POINT:
            number.is_negative = False
        number.scale = 0
    del dig[i:]


def _round_up(dig, i, correctly_rounded):
    if i >= len(dig) or correctly_rounded:
        return False
    return dig[i] >= "5"


def _digits(value, minimum):
    text = str(value)
    return "0" * (minimum - len(text)) + text


def _format_fixed(out, number, max_digits, group_digits, decimal, group):
    dig_pos = number.scale
    dig = number.digits
    cur = 0
    if dig_pos > 0:
        if group_digits is not None:
            group_index = 0
            group_size = 0
            if group_digits:
                count = group_digits[0]
                while dig_pos > count:
                    group_size = group_digits[group_index]
                    if group_size == 0:
                        break
                    if group_index < len(group_digits) - 1:
                        group_index += 1
                    count += group_digits[group_index]
                group_size = 0 if count == 0 else group_digits[0]
            group_index = 0
            digit_count = 0
            start = min(dig_pos, len(dig))
            tokens = []
            for i in range(dig_pos - 1, -1, -1):
                tokens.append(dig[i] if i < start else "0")
                if group_size > 0:
                    digit_count += 1
                    if digit_count == group_size and i != 0:
                        tokens.append(group)
                        if group_index < len(group_digits) - 1:
                            group_index += 1
                            group_size = group_digits[group_index]
                        digit_count = 0
            out.append("".join(reversed(tokens)))
            cur = start
        else:
            while True:
                if cur < len(dig):
                    out.append(dig[cur])
                    cur += 1
                else:
                    out.append("0")
                dig_pos -= 1
                if dig_pos <= 0:
                    break
    else:
        out.append("0")
    if max_digits > 0:
        out.append(decimal)
        if dig_pos < 0:
            zeroes = min(-dig_pos, max_digits)
            out.append("0" * zeroes)
            dig_pos += zeroes
            max_digits -= zeroes
        while max_digits > 0:
            if cur < len(dig):
                out.append(dig[cur])
                cur += 1
            else:
                out.append("0")
            max_digits -= 1


def _format_currency(out, number, max_digits, info):
    pattern = (NEGATIVE_CURRENCY[info.currency_negative_pattern] if number.is_negative
               else POSITIVE_CURRENCY[info.currency_positive_pattern])
    for ch in pattern:
        if ch == "#":
            _format_fixed(out, number, max_digits, info._currency_group_sizes, info.currency_decimal_separator,
                         info.currency_group_separator)
        elif ch == "-":
            out.append(info.negative_sign)
        elif ch == "$":
            out.append(info.currency_symbol)
        else:
            out.append(ch)


def _format_number(out, number, max_digits, info):
    pattern = NEGATIVE_NUMBER[info.number_negative_pattern] if number.is_negative else "#"
    for ch in pattern:
        if ch == "#":
            _format_fixed(out, number, max_digits, info._number_group_sizes, info.number_decimal_separator,
                         info.number_group_separator)
        elif ch == "-":
            out.append(info.negative_sign)
        else:
            out.append(ch)


def _format_percent(out, number, max_digits, info):
    pattern = (NEGATIVE_PERCENT[info.percent_negative_pattern] if number.is_negative
               else POSITIVE_PERCENT[info.percent_positive_pattern])
    for ch in pattern:
        if ch == "#":
            _format_fixed(out, number, max_digits, info._percent_group_sizes, info.percent_decimal_separator,
                         info.percent_group_separator)
        elif ch == "-":
            out.append(info.negative_sign)
        elif ch == "%":
            out.append(info.percent_symbol)
        else:
            out.append(ch)


def _format_exponent(out, info, value, exp_char, min_digits, positive_sign):
    out.append(exp_char)
    if value < 0:
        out.append(info.negative_sign)
        value = -value
    elif positive_sign:
        out.append(info.positive_sign)
    out.append(_digits(value, min_digits) if value or min_digits else "")


def _format_scientific(out, number, max_digits, info, exp_char):
    dig = number.digits
    out.append(dig[0] if dig else "0")
    cur = 1 if dig else 0
    if max_digits != 1:
        out.append(info.number_decimal_separator)
    while max_digits > 1:
        max_digits -= 1
        if cur < len(dig):
            out.append(dig[cur])
            cur += 1
        else:
            out.append("0")
    exponent = 0 if not dig else number.scale - 1
    _format_exponent(out, info, exponent, exp_char, 3, True)


def _format_general(out, number, max_digits, info, exp_char, suppress_scientific):
    dig_pos = number.scale
    scientific = False
    if not suppress_scientific and (dig_pos > max_digits or dig_pos < -3):
        dig_pos = 1
        scientific = True
    dig = number.digits
    cur = 0
    if dig_pos > 0:
        while True:
            if cur < len(dig):
                out.append(dig[cur])
                cur += 1
            else:
                out.append("0")
            dig_pos -= 1
            if dig_pos <= 0:
                break
    else:
        out.append("0")
    if cur < len(dig) or dig_pos < 0:
        out.append(info.number_decimal_separator)
        while dig_pos < 0:
            out.append("0")
            dig_pos += 1
        out.append("".join(dig[cur:]))
    if scientific:
        _format_exponent(out, info, number.scale - 1, exp_char, 2, True)


def _number_to_string(out, number, format, max_digits, info):
    correctly_rounded = number.kind == _numbers.FLOATING_POINT
    upper = format.upper()
    if upper == "C":
        if max_digits < 0:
            max_digits = info.currency_decimal_digits
        _round_number(number, number.scale + max_digits, correctly_rounded)
        _format_currency(out, number, max_digits, info)
    elif upper == "F":
        if max_digits < 0:
            max_digits = info.number_decimal_digits
        _round_number(number, number.scale + max_digits, correctly_rounded)
        if number.is_negative:
            out.append(info.negative_sign)
        _format_fixed(out, number, max_digits, None, info.number_decimal_separator, None)
    elif upper == "N":
        if max_digits < 0:
            max_digits = info.number_decimal_digits
        _round_number(number, number.scale + max_digits, correctly_rounded)
        _format_number(out, number, max_digits, info)
    elif upper == "E":
        if max_digits < 0:
            max_digits = DEFAULT_EXPONENT_PRECISION
        max_digits += 1
        _round_number(number, max_digits, correctly_rounded)
        if number.is_negative:
            out.append(info.negative_sign)
        _format_scientific(out, number, max_digits, info, format)
    elif upper in ("G", "R"):
        if max_digits < 1:
            max_digits = len(number.digits)
        _round_number(number, max_digits, correctly_rounded)
        if number.is_negative:
            out.append(info.negative_sign)
        _format_general(out, number, max_digits, info, "E" if format in "GR" else "e", False)
    elif upper == "P":
        if max_digits < 0:
            max_digits = info.percent_decimal_digits
        number.scale += 2
        _round_number(number, number.scale + max_digits, correctly_rounded)
        _format_percent(out, number, max_digits, info)
    else:
        raise _bad_format()


def _find_section(format, section):
    if section == 0:
        return 0
    src = 0
    while True:
        if src >= len(format):
            return 0
        ch = format[src]
        src += 1
        if ch in "'\"":
            while src < len(format) and format[src] != "\0":
                src += 1
                if format[src - 1] == ch:
                    break
        elif ch == "\\":
            if src < len(format) and format[src] != "\0":
                src += 1
        elif ch == ";":
            section -= 1
            if section != 0:
                continue
            if src < len(format) and format[src] != "\0" and format[src] != ";":
                return src
            return 0
        elif ch == "\0":
            return 0


def _section_end(format, src):
    return src >= len(format) or format[src] == "\0" or format[src] == ";"


def _number_to_string_format(out, number, format, info):
    dig = number.digits
    section = _find_section(format, 2 if not dig else 1 if number.is_negative else 0)
    while True:
        digit_count = 0
        decimal_pos = -1
        first_digit = NO_DIGIT
        last_digit = 0
        scientific = False
        thousand_pos = -1
        thousand_count = 0
        thousand_seps = False
        scale_adjust = 0
        src = section
        while not _section_end(format, src):
            ch = format[src]
            src += 1
            if ch == "#":
                digit_count += 1
            elif ch == "0":
                if first_digit == NO_DIGIT:
                    first_digit = digit_count
                digit_count += 1
                last_digit = digit_count
            elif ch == ".":
                if decimal_pos < 0:
                    decimal_pos = digit_count
            elif ch == ",":
                if digit_count > 0 and decimal_pos < 0:
                    if thousand_pos >= 0:
                        if thousand_pos == digit_count:
                            thousand_count += 1
                            continue
                        thousand_seps = True
                    thousand_pos = digit_count
                    thousand_count = 1
            elif ch == "%":
                scale_adjust += 2
            elif ch == PER_MILLE:
                scale_adjust += 3
            elif ch in "'\"":
                while src < len(format) and format[src] != "\0":
                    src += 1
                    if format[src - 1] == ch:
                        break
            elif ch == "\\":
                if src < len(format) and format[src] != "\0":
                    src += 1
            elif ch in "Ee":
                if ((src < len(format) and format[src] == "0")
                        or (src + 1 < len(format) and format[src] in "+-" and format[src + 1] == "0")):
                    src += 1
                    while src < len(format) and format[src] == "0":
                        src += 1
                    scientific = True
        if decimal_pos < 0:
            decimal_pos = digit_count
        if thousand_pos >= 0:
            if thousand_pos == decimal_pos:
                scale_adjust -= thousand_count * 3
            else:
                thousand_seps = True
        if dig:
            number.scale += scale_adjust
            pos = digit_count if scientific else number.scale + digit_count - decimal_pos
            _round_number(number, pos, False)
            if not dig:
                src = _find_section(format, 2)
                if src != section:
                    section = src
                    continue
        else:
            if number.kind != _numbers.FLOATING_POINT:
                number.is_negative = False
            number.scale = 0
        break
    first_digit = decimal_pos - first_digit if first_digit < decimal_pos else 0
    last_digit = decimal_pos - last_digit if last_digit > decimal_pos else 0
    if scientific:
        dig_pos = decimal_pos
        adjust = 0
    else:
        dig_pos = max(number.scale, decimal_pos)
        adjust = number.scale - decimal_pos
    src = section
    separators = []
    if thousand_seps and info.number_group_separator:
        group_digits = info._number_group_sizes
        group_index = 0
        total = group_digits[0] if group_digits else 0
        group_size = total
        total_digits = dig_pos + (adjust if adjust < 0 else 0)
        num_digits = max(first_digit, total_digits)
        while num_digits > total:
            if group_size == 0:
                break
            separators.append(total)
            if group_index < len(group_digits) - 1:
                group_index += 1
                group_size = group_digits[group_index]
            total += group_size
    counter = len(separators) - 1
    start = len(out)
    if number.is_negative and section == 0 and number.scale != 0:
        out.append(info.negative_sign)
    decimal_written = False
    cur = 0

    def separator():
        nonlocal counter
        if thousand_seps and dig_pos > 1 and counter >= 0 and dig_pos == separators[counter] + 1:
            out.append(info.number_group_separator)
            counter -= 1

    while not _section_end(format, src):
        ch = format[src]
        src += 1
        if adjust > 0 and ch in "#0.":
            while adjust > 0:
                if cur < len(dig):
                    out.append(dig[cur])
                    cur += 1
                else:
                    out.append("0")
                separator()
                dig_pos -= 1
                adjust -= 1
        if ch in "#0":
            if adjust < 0:
                adjust += 1
                c = "0" if dig_pos <= first_digit else ""
            elif cur < len(dig):
                c = dig[cur]
                cur += 1
            else:
                c = "0" if dig_pos > last_digit else ""
            if c:
                out.append(c)
                separator()
            dig_pos -= 1
        elif ch == ".":
            if dig_pos != 0 or decimal_written:
                continue
            if last_digit < 0 or (decimal_pos < digit_count and cur < len(dig)):
                out.append(info.number_decimal_separator)
                decimal_written = True
        elif ch == PER_MILLE:
            out.append(info.per_mille_symbol)
        elif ch == "%":
            out.append(info.percent_symbol)
        elif ch == ",":
            pass
        elif ch in "'\"":
            while src < len(format) and format[src] != "\0" and format[src] != ch:
                out.append(format[src])
                src += 1
            if src < len(format) and format[src] != "\0":
                src += 1
        elif ch == "\\":
            if src < len(format) and format[src] != "\0":
                out.append(format[src])
                src += 1
        elif ch in "Ee":
            positive_sign = False
            i = 0
            if scientific:
                if src < len(format) and format[src] == "0":
                    i += 1
                elif src + 1 < len(format) and format[src] == "+" and format[src + 1] == "0":
                    positive_sign = True
                elif src + 1 < len(format) and format[src] == "-" and format[src + 1] == "0":
                    pass
                else:
                    out.append(ch)
                    continue
                src += 1
                while src < len(format) and format[src] == "0":
                    i += 1
                    src += 1
                i = min(i, MAX_EXPONENT_DIGITS)
                exponent = 0 if not dig else number.scale - decimal_pos
                _format_exponent(out, info, exponent, ch, i, positive_sign)
                scientific = False
            else:
                out.append(ch)
                if src < len(format):
                    if format[src] in "+-":
                        out.append(format[src])
                        src += 1
                    while src < len(format) and format[src] == "0":
                        out.append(format[src])
                        src += 1
        else:
            out.append(ch)
    if number.is_negative and section == 0 and number.scale == 0 and "".join(out[start:]):
        out.insert(start, info.negative_sign)


def _format_integer(value, bits, format, provider):
    if not format:
        if value >= 0:
            return str(value)
        return _info(provider).negative_sign + str(-value)
    fmt, digits = _parse_format_specifier(format)
    upper = fmt.upper()
    if (digits < 1) if upper == "G" else upper == "D":
        text = _digits(abs(value), max(digits, 1))
        return text if value >= 0 else _info(provider).negative_sign + text
    if upper == "X":
        text = _hex(value & ((1 << bits) - 1), fmt == "x")
        return "0" * (max(digits, 1) - len(text)) + text
    if upper == "B":
        text = bin(value & ((1 << bits) - 1))[2:]
        return "0" * (max(digits, 1) - len(text)) + text
    info = _info(provider)
    number = _numbers.integer(value)
    out = []
    if fmt != "\0":
        _number_to_string(out, number, fmt, digits, info)
    else:
        _number_to_string_format(out, number, format, info)
    return "".join(out)


def _hex(value, lower):
    return f"{value:x}" if lower else f"{value:X}"


def _floating_precision(fmt, precision, info):
    if fmt == "\0":
        return precision, precision, True
    max_digits = precision
    lower = fmt.lower()
    if lower == "c":
        if precision == -1:
            precision = info.currency_decimal_digits
        significant = False
    elif lower == "e":
        if precision == -1:
            precision = DEFAULT_EXPONENT_PRECISION
        precision += 1
        significant = True
    elif lower in ("f", "n"):
        if precision == -1:
            precision = info.number_decimal_digits
        significant = False
    elif lower == "g":
        if precision == 0:
            precision = -1
        significant = True
    elif lower == "p":
        if precision == -1:
            precision = info.percent_decimal_digits
        precision += 2
        significant = False
    elif lower == "r":
        precision = -1
        significant = True
    else:
        raise _bad_format()
    return max_digits, precision, significant


def _format_float(value, bits, kind, format, provider):
    info = _info(provider)
    if math.isnan(value):
        return info.na_n_symbol
    negative = (bits >> kind.sign_shift) & 1 == 1
    if math.isinf(value):
        return info.negative_infinity_symbol if negative else info.positive_infinity_symbol
    fmt, precision = _parse_format_specifier(format or "")
    if fmt == "\0":
        precision = kind.custom_precision
    number = _numbers.NumberBuffer(_numbers.FLOATING_POINT)
    number.is_negative = negative
    max_digits, precision, significant = _floating_precision(fmt, precision, info)
    if value != 0:
        _numbers.dragon4(bits, kind, precision, significant, number)
    out = []
    if fmt != "\0":
        if precision == -1:
            max_digits = max(len(number.digits), kind.round_trip_digits)
        _number_to_string(out, number, fmt, max_digits, info)
    else:
        _number_to_string_format(out, number, format, info)
    return "".join(out)


class NumberFormatting:

    @staticmethod
    def int32(value, format=None, provider=None):
        return _format_integer(int(value), INT32_BITS, format, provider)

    @staticmethod
    def uint32(value, format=None, provider=None):
        return _format_integer(int(value) & ((1 << INT32_BITS) - 1), INT32_BITS, format, provider)

    @staticmethod
    def int64(value, format=None, provider=None):
        return _format_integer(int(value), INT64_BITS, format, provider)

    @staticmethod
    def single(value, format=None, provider=None):
        bits = _numbers.single_bits(float(value))
        return _format_float(_numbers.single_value(float(value)), bits, _numbers.SINGLE, format, provider)

    @staticmethod
    def double(value, format=None, provider=None):
        value = float(value)
        return _format_float(value, _numbers.double_bits(value), _numbers.DOUBLE, format, provider)
