from __future__ import annotations

from dotnet.globalization.gregoriancalendar import GregorianCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import FormatException
    from dotnet.globalization import _datewords
    from dotnet.globalization import _errors
    from dotnet.globalization import _hebrewnumber
    from dotnet.globalization import _localzone
    from dotnet.globalization import _ticks
    from dotnet.globalization import datetimeformatinfo
    from dotnet.globalization.datetimeformatinfo import DateTimeFormatInfo
    from dotnet.globalization.gregoriancalendar import default_instance
else:
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    _datewords = _lazy_import(globals(), '_datewords', 'dotnet.globalization', '_datewords')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    _hebrewnumber = _lazy_import(globals(), '_hebrewnumber', 'dotnet.globalization', '_hebrewnumber')
    _localzone = _lazy_import(globals(), '_localzone', 'dotnet.globalization', '_localzone')
    _ticks = _lazy_import(globals(), '_ticks', 'dotnet.globalization', '_ticks')
    datetimeformatinfo = _lazy_import(globals(), 'datetimeformatinfo', 'dotnet.globalization', 'datetimeformatinfo')
    DateTimeFormatInfo = _lazy_import(globals(), 'DateTimeFormatInfo', 'dotnet.globalization.datetimeformatinfo', 'DateTimeFormatInfo')
    default_instance = _lazy_import(globals(), 'default_instance', 'dotnet.globalization.gregoriancalendar', 'default_instance')

INVALID_STRING = "Input string was not in a correct format."
BAD_QUOTE = "Cannot find a matching quote character for the character '{0}'."
MAX_FRACTION_DIGITS = 7
HEBREW = 8
JAPAN = 3
TAIWAN = 4
HIJRI = 6
JULIAN = 13
PERSIAN = 22
UMALQURA = 23
TIME_ONLY_CALENDARS = (JAPAN, TAIWAN, HIJRI, HEBREW, JULIAN, UMALQURA, PERSIAN)
HIGH_SURROGATE = 0xD800
SUPPLEMENTARY = 0x10000


def _repeat(format, pos, ch):
    index = pos + 1
    while index < len(format) and format[index] == ch:
        index += 1
    return index - pos


def _digits(value, minimum):
    return f"{value:0{minimum}d}"


def _month_name(month, names):
    if not 0 <= month - 1 < len(names):
        raise _errors.out_of_range("month", month, 1, len(names))
    return names[month - 1]


def _hebrew_month_name(value, month, count, info):
    cal = info.calendar
    if cal.is_leap_year(cal.get_year(value)):
        return _month_name(month, info._leap_year_names())
    if month >= 7:
        month += 1
    if count == 3:
        return info.get_abbreviated_month_name(month)
    return info.get_month_name(month)


def _quoted(format, pos, out):
    begin = pos
    quote = format[pos]
    pos += 1
    while pos < len(format):
        ch = format[pos]
        pos += 1
        if ch == quote:
            return pos - begin
        if ch == "\\":
            if pos >= len(format):
                raise FormatException(INVALID_STRING)
            out.append(format[pos])
            pos += 1
        else:
            out.append(ch)
    raise FormatException(BAD_QUOTE.format(quote))


def _next_char(format, pos):
    return format[pos + 1] if pos + 1 < len(format) else ""


def _use_genitive(format, index, count, pattern):
    i = index - 1
    while i >= 0 and format[i] != pattern:
        i -= 1
    if i >= 0:
        repeat = 0
        i -= 1
        while i >= 0 and format[i] == pattern:
            repeat += 1
            i -= 1
        if repeat <= 1:
            return True
    i = index + count
    while i < len(format) and format[i] != pattern:
        i += 1
    if i < len(format):
        repeat = 0
        i += 1
        while i < len(format) and format[i] == pattern:
            repeat += 1
            i += 1
        if repeat <= 1:
            return True
    return False


def _first_unit(text):
    if not text or ord(text[0]) < SUPPLEMENTARY:
        return text[:1]
    return chr(HIGH_SURROGATE + ((ord(text[0]) - SUPPLEMENTARY) >> 10))


def _drop_dot(out):
    while out and not out[-1]:
        out.pop()
    if out and out[-1].endswith("."):
        out[-1] = out[-1][:-1]


def _time_zone(value, count, time_only, out):
    ticks = _ticks.ticks(value)
    if time_only and ticks < _ticks.PER_DAY:
        offset = _localzone.local_offset(_localzone.now_ticks())
    else:
        offset = _localzone.local_offset(ticks)
    out.append("+" if offset >= 0 else "-")
    offset = abs(offset)
    hours = offset // _ticks.PER_HOUR % 24
    minutes = offset // _ticks.PER_MINUTE % 60
    if count <= 1:
        out.append(str(hours))
    elif count == 2:
        out.append(_digits(hours, 2))
    else:
        out.append(_digits(hours, 2) + ":" + _digits(minutes, 2))


def _year(value, format, i, count, info, cal, out):
    year = cal.get_year(value)
    following = format[i + count:i + count + 2]
    if (cal._id() == JAPAN and year == 1
            and (following[:1] == datetimeformatinfo.CJK_YEAR or following == "'" + datetimeformatinfo.CJK_YEAR)):
        out.append(datetimeformatinfo.JAPANESE_ERA_START)
    elif info._has_force_two_digit_years():
        out.append(_digits(year, min(count, 2)))
    elif cal._id() == HEBREW:
        out.append(_hebrewnumber.text(year))
    elif count <= 2:
        out.append(_digits(year % 100, count))
    else:
        out.append(_digits(year, count))


def _month(value, format, i, count, info, cal, out):
    month = cal.get_month(value)
    hebrew = cal._id() == HEBREW
    if count <= 2:
        out.append(_hebrewnumber.text(month) if hebrew else _digits(month, count))
    elif hebrew:
        out.append(_hebrew_month_name(value, month, count, info))
    elif info._format_flags() & _datewords.USE_GENITIVE_MONTH:
        if _use_genitive(format, i, count, "d"):
            out.append(_month_name(month, info._genitive(count == 3)))
        elif count == 3:
            out.append(info.get_abbreviated_month_name(month))
        else:
            out.append(info.get_month_name(month))
    elif count == 3:
        out.append(info.get_abbreviated_month_name(month))
    else:
        out.append(info.get_month_name(month))


def _fraction(value, ch, count, out):
    if count > MAX_FRACTION_DIGITS:
        raise FormatException(INVALID_STRING)
    fraction = _ticks.ticks(value) % _ticks.PER_SECOND // 10 ** (MAX_FRACTION_DIGITS - count)
    if ch == "f":
        out.append(_digits(fraction, count))
        return
    while count > 0 and fraction % 10 == 0:
        fraction //= 10
        count -= 1
    if count > 0:
        out.append(_digits(fraction, count))
    else:
        _drop_dot(out)


def _customized(value, format, info, out):
    cal = info.calendar
    time_only = True
    i = 0
    while i < len(format):
        ch = format[i]
        count = 1
        if ch == "g":
            count = _repeat(format, i, ch)
            out.append(info.get_era_name(cal.get_era(value)))
        elif ch == "h":
            count = _repeat(format, i, ch)
            out.append(_digits(value.hour % 12 or 12, min(count, 2)))
        elif ch == "H":
            count = _repeat(format, i, ch)
            out.append(_digits(value.hour, min(count, 2)))
        elif ch == "m":
            count = _repeat(format, i, ch)
            out.append(_digits(value.minute, min(count, 2)))
        elif ch == "s":
            count = _repeat(format, i, ch)
            out.append(_digits(value.second, min(count, 2)))
        elif ch in "fF":
            count = _repeat(format, i, ch)
            _fraction(value, ch, count, out)
        elif ch == "t":
            count = _repeat(format, i, ch)
            designator = info.am_designator if value.hour < 12 else info.pm_designator
            out.append(_first_unit(designator) if count == 1 else designator)
        elif ch == "d":
            count = _repeat(format, i, ch)
            if count <= 2:
                day = cal.get_day_of_month(value)
                out.append(_hebrewnumber.text(day) if cal._id() == HEBREW else _digits(day, count))
            elif count == 3:
                out.append(info.get_abbreviated_day_name(int(cal.get_day_of_week(value))))
            else:
                out.append(info.get_day_name(int(cal.get_day_of_week(value))))
            time_only = False
        elif ch == "M":
            count = _repeat(format, i, ch)
            _month(value, format, i, count, info, cal, out)
            time_only = False
        elif ch == "y":
            count = _repeat(format, i, ch)
            _year(value, format, i, count, info, cal, out)
            time_only = False
        elif ch == "z":
            count = _repeat(format, i, ch)
            _time_zone(value, count, time_only, out)
        elif ch == "K":
            pass
        elif ch == ":":
            out.append(info.time_separator)
        elif ch == "/":
            out.append(info.date_separator)
        elif ch in "'\"":
            count = _quoted(format, i, out)
        elif ch == "%":
            next_char = _next_char(format, i)
            if not next_char or next_char == "%":
                raise FormatException(INVALID_STRING)
            _customized(value, next_char, info, out)
            count = 2
        elif ch == "\\":
            next_char = _next_char(format, i)
            if not next_char:
                raise FormatException(INVALID_STRING)
            out.append(next_char)
            count = 2
        else:
            out.append(ch)
        i += count


def _expand(format, info):
    if format == "d":
        return info.short_date_pattern
    if format == "D":
        return info.long_date_pattern
    if format == "f":
        return info.long_date_pattern + " " + info.short_time_pattern
    if format == "F" or format == "U":
        return info.full_date_time_pattern
    if format == "g":
        return info.short_date_pattern + " " + info.short_time_pattern
    if format == "G":
        return info.short_date_pattern + " " + info.long_time_pattern
    if format in "mM":
        return info.month_day_pattern
    if format in "oO":
        return datetimeformatinfo.ROUNDTRIP
    if format in "rR":
        return info.rfc_1123_pattern
    if format == "s":
        return info.sortable_date_time_pattern
    if format == "t":
        return info.short_time_pattern
    if format == "T":
        return info.long_time_pattern
    if format == "u":
        return info.universal_sortable_date_time_pattern
    if format in "yY":
        return info.year_month_pattern
    raise FormatException(INVALID_STRING)


def _date(value):
    return f"{value.year:04d}-{value.month:02d}-{value.day:02d}"


def _time(value):
    return f"{value.hour:02d}:{value.minute:02d}:{value.second:02d}"


def _roundtrip(value):
    return _date(value) + "T" + _time(value) + "." + _digits(_ticks.ticks(value) % _ticks.PER_SECOND, 7)


def _rfc1123(value):
    invariant = DateTimeFormatInfo.invariant_info
    return (invariant.abbreviated_day_names[_ticks.day_of_week(value)] + ", " + _digits(value.day, 2) + " "
            + invariant.abbreviated_month_names[value.month - 1] + " " + _digits(value.year, 4) + " "
            + _time(value) + " GMT")


def _sortable(value):
    return _date(value) + "T" + _time(value)


def _universal_sortable(value):
    return _date(value) + " " + _time(value) + "Z"


def _to_universal(value):
    ticks = _ticks.ticks(value)
    ticks -= _localzone.local_offset(ticks)
    return _ticks.from_ticks(min(max(ticks, _ticks.MIN_TICKS), _ticks.MAX_TICKS))


def _is_time_only_special_case(value, info):
    return _ticks.ticks(value) < _ticks.PER_DAY and info.calendar._id() in TIME_ONLY_CALENDARS


class DateTimeFormatting:

    @staticmethod
    def format(value, format=None, provider=None):
        if not format:
            info = DateTimeFormatInfo.get_instance(provider)
            if _is_time_only_special_case(value, info):
                return _sortable(value)
            format = _expand("G", info)
        elif len(format) == 1:
            if format in "oO":
                return _roundtrip(value)
            if format in "rR":
                return _rfc1123(value)
            if format == "s":
                return _sortable(value)
            if format == "u":
                return _universal_sortable(value)
            info = DateTimeFormatInfo.get_instance(provider)
            if format == "U":
                if type(info.calendar) is not GregorianCalendar:
                    info = info.clone()
                    info.calendar = default_instance()
                value = _to_universal(value)
            format = _expand(format, info)
        else:
            info = DateTimeFormatInfo.get_instance(provider)
        out = []
        _customized(value, format, info, out)
        return "".join(out)
