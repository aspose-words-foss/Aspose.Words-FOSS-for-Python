from __future__ import annotations
from datetime import datetime, timedelta, timezone

from dotnet.exceptions import ArgumentOutOfRangeException

from dotnet.globalization import _ticks
from dotnet.globalization._dtstring import TokenType, NUMBER
from dotnet.globalization.datetimestyles import DateTimeStyles
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import FormatException
    from dotnet.globalization import _chars
    from dotnet.globalization import _cs
    from dotnet.globalization import _datewords
    from dotnet.globalization import _localzone
    from dotnet.globalization import datetimeformatinfo
    from dotnet.globalization import gregoriancalendar
    from dotnet.globalization._dtstring import DTString
    from dotnet.globalization.calendar import Calendar
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    _chars = _lazy_import(globals(), '_chars', 'dotnet.globalization', '_chars')
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')
    _datewords = _lazy_import(globals(), '_datewords', 'dotnet.globalization', '_datewords')
    _localzone = _lazy_import(globals(), '_localzone', 'dotnet.globalization', '_localzone')
    datetimeformatinfo = _lazy_import(globals(), 'datetimeformatinfo', 'dotnet.globalization', 'datetimeformatinfo')
    gregoriancalendar = _lazy_import(globals(), 'gregoriancalendar', 'dotnet.globalization', 'gregoriancalendar')
    DTString = _lazy_import(globals(), 'DTString', 'dotnet.globalization._dtstring', 'DTString')
    Calendar = _lazy_import(globals(), 'Calendar', 'dotnet.globalization.calendar', 'Calendar')

STATES = (
    (0, 20, 34, 1, 3, 18, 20, 6, 6, 16, 17, 0, 11, 11, 20, 0, 0, 20),
    (20, 21, 35, 2, 5, 20, 24, 8, 9, 10, 20, 1, 12, 13, 32, 1, 1, 20),
    (21, 22, 36, 22, 20, 18, 25, 25, 20, 20, 17, 2, 38, 20, 38, 2, 2, 20),
    (20, 21, 20, 4, 5, 20, 24, 7, 9, 20, 20, 3, 12, 13, 32, 20, 3, 20),
    (21, 22, 34, 22, 20, 18, 25, 25, 20, 26, 17, 4, 38, 20, 38, 20, 4, 20),
    (20, 22, 22, 22, 20, 20, 25, 25, 20, 26, 20, 5, 38, 20, 38, 20, 5, 20),
    (20, 23, 20, 7, 9, 20, 20, 20, 20, 20, 20, 6, 14, 15, 33, 20, 6, 20),
    (23, 25, 25, 25, 20, 18, 20, 20, 20, 26, 17, 7, 31, 20, 31, 20, 7, 20),
    (24, 25, 25, 25, 20, 18, 20, 20, 20, 26, 17, 8, 31, 20, 31, 20, 8, 20),
    (20, 25, 20, 25, 20, 20, 20, 20, 20, 20, 20, 9, 31, 20, 31, 20, 9, 20),
    (28, 29, 29, 29, 20, 18, 20, 20, 20, 10, 17, 10, 20, 20, 20, 20, 10, 20),
    (20, 32, 20, 12, 13, 20, 33, 14, 15, 14, 20, 11, 20, 20, 20, 20, 11, 20),
    (32, 30, 30, 30, 20, 20, 31, 31, 20, 20, 20, 12, 20, 20, 20, 20, 12, 20),
    (20, 30, 30, 30, 20, 20, 31, 31, 20, 20, 20, 12, 20, 20, 20, 20, 12, 20),
    (33, 31, 31, 31, 20, 20, 20, 20, 20, 20, 20, 14, 20, 20, 20, 20, 14, 20),
    (20, 31, 31, 31, 20, 20, 20, 20, 20, 20, 20, 14, 20, 20, 20, 20, 14, 20),
    (26, 27, 34, 18, 20, 18, 20, 20, 20, 16, 17, 16, 20, 20, 20, 20, 16, 20),
    (37, 37, 37, 18, 3, 20, 20, 20, 20, 16, 17, 17, 20, 20, 20, 17, 17, 20),
    (20, 35, 35, 35, 20, 19, 24, 8, 20, 20, 17, 20, 20, 20, 20, 18, 18, 35),
    (20, 36, 36, 36, 20, 20, 20, 20, 20, 20, 17, 19, 20, 20, 20, 19, 19, 36),
)
END, NUM_END, NUM_AMPM, NUM_SPACE, NUM_DATESEP, NUM_TIMESEP, MONTH_END, MONTH_SPACE, MONTH_DATESEP = range(9)
(NUM_DATESUFF, NUM_TIMESUFF, DAY_OF_WEEK, YEAR_SPACE, YEAR_DATESEP, YEAR_END, TIME_ZONE, ERA,
 NUM_UTC_TIME_MARK) = range(9, 18)
UNK, NUM_LOCAL_TIME_MARK = 18, 19
(BEGIN, N, NN, D_Nd, D_NN, D_NNd, D_M, D_MN, D_NM, D_MNd, D_NDS, D_Y, D_YN, D_YNd, D_YM, D_YMd, D_S, T_S, T_Nt,
 T_NNt, ERROR, DX_NN, DX_NNN, DX_MN, DX_NM, DX_MNN, DX_DS, DX_DSN, DX_NDS, DX_NNDS, DX_YNN, DX_YMN, DX_YN, DX_YM,
 TX_N, TX_NN, TX_NNN, TX_TS, DX_NNY) = range(39)
TM_NOT_SET, TM_AM, TM_PM = -1, 0, 1
ORDER_YMD, ORDER_MDY, ORDER_DMY, ORDER_YDM, ORDER_YM, ORDER_MY, ORDER_MD, ORDER_DM = range(8)
HAVE_YEAR = 0x1
HAVE_MONTH = 0x2
HAVE_DAY = 0x4
HAVE_HOUR = 0x8
HAVE_MINUTE = 0x10
HAVE_SECOND = 0x20
HAVE_TIME = 0x40
HAVE_DATE = 0x80
TIME_ZONE_USED = 0x100
TIME_ZONE_UTC = 0x200
CAPTURE_OFFSET = 0x800
YEAR_DEFAULT = 0x1000
ASSUME_LOCAL = 0x20
ASSUME_UNIVERSAL = 0x40
ADJUST_TO_UNIVERSAL = 0x10
ROUNDTRIP_KIND = 0x80
NO_CURRENT_DATE_DEFAULT = 0x8
VALID_STYLES = 0xFF
TIME_DELIMITER = ":"
FRACTION_DOT = "."
FRACTION_COMMA = ","
MAX_OFFSET = 14 * _ticks.PER_HOUR
MIN_TICKS = 0
MAX_TICKS = _ticks.MAX_TICKS
UNSPECIFIED, UTC, LOCAL = "Unspecified", "Utc", "Local"
BAD_DATE_PATTERN = "Could not determine the order of year, month, and date from '{0}'."
BAD_DATE_TIME = "String '{0}' was not recognized as a valid DateTime."
BAD_DATE_TIME_CALENDAR = "The DateTime represented by the string '{0}' is not supported in calendar '{1}'."
BAD_DAY_OF_WEEK = "String '{0}' was not recognized as a valid DateTime because the day of week was incorrect."
DATE_OUT_OF_RANGE = "The DateTime represented by the string '{0}' is out of range."
MISSING_INCOMPLETE_DATE = "There must be at least a partial date with a year present in the input string '{0}'."
OFFSET_OUT_OF_RANGE = "The time zone offset of string '{0}' must be within plus or minus 14 hours."
UNKNOWN_WORD = ("The string '{0}' was not recognized as a valid DateTime. There is an unknown word starting at "
                "index '{1}'.")
UTC_OUT_OF_RANGE = "The UTC representation of the date '{0}' falls outside the year range 1-9999."
OFFSET_STYLES = "The DateTimeStyles value 'NoCurrentDateDefault' is not allowed when parsing DateTimeOffset."
INVALID_DATE_TIME_STYLES = "An undefined DateTimeStyles value is being used."
CONFLICTING_STYLES = "The DateTimeStyles values AssumeLocal and AssumeUniversal cannot be used together."
OFFSET_RANGE = "Offset must be within plus or minus 14 hours."
OFFSET_PRECISION = "Offset must be specified in whole minutes."
MAX_OFFSET_MINUTES = 840
UTC_RANGE = "The UTC time represented when the offset is applied must be between year 0 and 10,000."


class _Result:

    def __init__(self, text):
        self.text = text
        self.year = self.month = self.day = -1
        self.hour = self.minute = self.second = 0
        self.era = -1
        self.flags = 0
        self.offset = 0
        self.calendar = None
        self.parsed = 0
        self.kind = UNSPECIFIED
        self.failure = None
        self.argument = text
        self.index = 0

    def set_date(self, year, month, day):
        self.year, self.month, self.day = year, month, day

    def bad(self):
        self.failure = BAD_DATE_TIME

    def fail(self, failure, argument=None, index=None):
        self.failure = failure
        if argument is not None:
            self.argument = argument
        if index is not None:
            self.index = index


class _Raw:

    def __init__(self):
        self.num = []
        self.month = -1
        self.year = -1
        self.day_of_week = -1
        self.time_mark = TM_NOT_SET
        self.fraction = -1.0
        self.same_separators = False

    @property
    def count(self):
        return len(self.num)


class _Token:

    def __init__(self):
        self.dtt = UNK
        self.suffix = TokenType.SEP_Unk
        self.num = 0


class _Parse:

    def __init__(self, text, dtfi, styles, result):
        self.dtfi = dtfi
        self.styles = styles
        self.result = result
        self.raw = _Raw()
        self.token = _Token()
        self.dtstr = DTString(text, dtfi)


def _parse_fraction(dtstr):
    result, base, digits = 0.0, 0.1, 0
    while dtstr.get_next() and _chars.is_ascii_digit(dtstr.current):
        result += (ord(dtstr.current) - 48) * base
        base *= 0.1
        digits += 1
    return digits > 0, result


def _parse_time_zone(dtstr):
    sub = dtstr.get_sub_string()
    if sub.length != 1:
        return False, 0
    sign = sub[0]
    if sign not in "+-":
        return False, 0
    dtstr.consume_sub_string(sub)
    sub = dtstr.get_sub_string()
    if sub.type != NUMBER:
        return False, 0
    value, length = sub.value, sub.length
    minutes = 0
    if length in (1, 2):
        hours = value
        dtstr.consume_sub_string(sub)
        sub = dtstr.get_sub_string()
        if sub.length == 1 and sub[0] == TIME_DELIMITER:
            dtstr.consume_sub_string(sub)
            sub = dtstr.get_sub_string()
            if sub.type != NUMBER or sub.length < 1 or sub.length > 2:
                return False, 0
            minutes = sub.value
            dtstr.consume_sub_string(sub)
    elif length in (3, 4):
        hours, minutes = value // 100, value % 100
        dtstr.consume_sub_string(sub)
    else:
        return False, 0
    if minutes < 0 or minutes >= 60:
        return False, 0
    offset = hours * _ticks.PER_HOUR + minutes * _ticks.PER_MINUTE
    return True, -offset if sign == "-" else offset


def _handle_time_zone(p):
    dtstr, result = p.dtstr, p.result
    if dtstr.index < len(dtstr.value) - 1:
        next_ch = dtstr.value[dtstr.index]
        whitespace = 0
        while _chars.is_white_space(next_ch) and dtstr.index + whitespace < len(dtstr.value) - 1:
            whitespace += 1
            next_ch = dtstr.value[dtstr.index + whitespace]
        if next_ch in "+-":
            dtstr.index += whitespace
            if result.flags & TIME_ZONE_USED:
                result.bad()
                return False
            result.flags |= TIME_ZONE_USED
            ok, result.offset = _parse_time_zone(dtstr)
            if not ok:
                result.bad()
                return False
    return True


def _restore(dtstr, index, ch):
    dtstr.index = index
    dtstr.current = ch


def _lex(dps, p):
    dtstr, dtok, raw, result, dtfi = p.dtstr, p.token, p.raw, p.result, p.dtfi
    dtok.dtt = UNK
    token, value = dtstr.get_regular_token(dtfi)
    if token in (TokenType.NumberToken, TokenType.YearNumberToken):
        if raw.count == 3 or value == -1:
            result.bad()
            return False
        if dps == T_NNt and dtstr.index < len(dtstr.value) - 1:
            if dtstr.value[dtstr.index] in (FRACTION_DOT, FRACTION_COMMA):
                _, raw.fraction = _parse_fraction(dtstr)
        if dps in (T_NNt, T_Nt) and dtstr.index < len(dtstr.value) - 1:
            if not _handle_time_zone(p):
                return False
        dtok.num = value
        if token == TokenType.YearNumberToken:
            if raw.year == -1:
                raw.year = value
                sep, before, before_ch = dtstr.get_separator_token(dtfi)
                if sep == TokenType.SEP_End:
                    dtok.dtt = YEAR_END
                elif sep in (TokenType.SEP_Am, TokenType.SEP_Pm):
                    if raw.time_mark == TM_NOT_SET:
                        raw.time_mark = TM_AM if sep == TokenType.SEP_Am else TM_PM
                        dtok.dtt = YEAR_SPACE
                    else:
                        result.bad()
                elif sep == TokenType.SEP_Space:
                    dtok.dtt = YEAR_SPACE
                elif sep == TokenType.SEP_Date:
                    dtok.dtt = YEAR_DATESEP
                elif sep == TokenType.SEP_Time:
                    if not raw.same_separators:
                        result.bad()
                        return False
                    dtok.dtt = YEAR_DATESEP
                elif sep == TokenType.SEP_DateOrOffset:
                    if STATES[dps][YEAR_DATESEP] == ERROR and STATES[dps][YEAR_SPACE] > ERROR:
                        _restore(dtstr, before, before_ch)
                        dtok.dtt = YEAR_SPACE
                    else:
                        dtok.dtt = YEAR_DATESEP
                elif sep in (TokenType.SEP_YearSuff, TokenType.SEP_MonthSuff, TokenType.SEP_DaySuff):
                    dtok.dtt = NUM_DATESUFF
                    dtok.suffix = sep
                elif sep in (TokenType.SEP_HourSuff, TokenType.SEP_MinuteSuff, TokenType.SEP_SecondSuff):
                    dtok.dtt = NUM_TIMESUFF
                    dtok.suffix = sep
                else:
                    result.bad()
                    return False
                return True
            result.bad()
            return False
        sep, before, before_ch = dtstr.get_separator_token(dtfi)
        if sep == TokenType.SEP_End:
            dtok.dtt = NUM_END
            raw.num.append(dtok.num)
        elif sep in (TokenType.SEP_Am, TokenType.SEP_Pm):
            if raw.time_mark == TM_NOT_SET:
                raw.time_mark = TM_AM if sep == TokenType.SEP_Am else TM_PM
                dtok.dtt = NUM_AMPM
                if dps == D_NN and not _terminal(DX_NN, p):
                    return False
                raw.num.append(dtok.num)
                if dps in (T_NNt, T_Nt) and not _handle_time_zone(p):
                    return False
            else:
                result.bad()
        elif sep == TokenType.SEP_Space:
            dtok.dtt = NUM_SPACE
            raw.num.append(dtok.num)
        elif sep == TokenType.SEP_Date:
            dtok.dtt = NUM_DATESEP
            raw.num.append(dtok.num)
        elif sep == TokenType.SEP_DateOrOffset:
            if STATES[dps][NUM_DATESEP] == ERROR and STATES[dps][NUM_SPACE] > ERROR:
                _restore(dtstr, before, before_ch)
                dtok.dtt = NUM_SPACE
            else:
                dtok.dtt = NUM_DATESEP
            raw.num.append(dtok.num)
        elif sep == TokenType.SEP_Time:
            if raw.same_separators and dps in (D_Y, D_YN, D_YNd, D_YM, D_YMd):
                dtok.dtt = NUM_DATESEP
            else:
                dtok.dtt = NUM_TIMESEP
            raw.num.append(dtok.num)
        elif sep == TokenType.SEP_YearSuff:
            try:
                dtok.num = dtfi.calendar.to_four_digit_year(value)
            except ArgumentOutOfRangeException:
                result.bad()
                return False
            dtok.dtt = NUM_DATESUFF
            dtok.suffix = sep
        elif sep in (TokenType.SEP_MonthSuff, TokenType.SEP_DaySuff):
            dtok.dtt = NUM_DATESUFF
            dtok.suffix = sep
        elif sep in (TokenType.SEP_HourSuff, TokenType.SEP_MinuteSuff, TokenType.SEP_SecondSuff):
            dtok.dtt = NUM_TIMESUFF
            dtok.suffix = sep
        elif sep == TokenType.SEP_LocalTimeMark:
            dtok.dtt = NUM_LOCAL_TIME_MARK
            raw.num.append(dtok.num)
        else:
            result.bad()
            return False
    elif token == TokenType.HebrewNumber:
        if value >= 100:
            if raw.year == -1:
                raw.year = value
                sep, before, before_ch = dtstr.get_separator_token(dtfi)
                if sep == TokenType.SEP_End:
                    dtok.dtt = YEAR_END
                elif sep == TokenType.SEP_Space:
                    dtok.dtt = YEAR_SPACE
                elif sep == TokenType.SEP_DateOrOffset and STATES[dps][YEAR_SPACE] > ERROR:
                    _restore(dtstr, before, before_ch)
                    dtok.dtt = YEAR_SPACE
                else:
                    result.bad()
                    return False
            else:
                result.bad()
                return False
        else:
            dtok.num = value
            raw.num.append(dtok.num)
            sep, before, before_ch = dtstr.get_separator_token(dtfi)
            if sep == TokenType.SEP_End:
                dtok.dtt = NUM_END
            elif sep in (TokenType.SEP_Space, TokenType.SEP_Date):
                dtok.dtt = NUM_DATESEP
            elif sep == TokenType.SEP_DateOrOffset:
                if STATES[dps][NUM_DATESEP] == ERROR and STATES[dps][NUM_SPACE] > ERROR:
                    _restore(dtstr, before, before_ch)
                    dtok.dtt = NUM_SPACE
                else:
                    dtok.dtt = NUM_DATESEP
            else:
                result.bad()
                return False
    elif token == TokenType.DayOfWeekToken:
        if raw.day_of_week == -1:
            raw.day_of_week = value
            dtok.dtt = DAY_OF_WEEK
        else:
            result.bad()
            return False
    elif token == TokenType.MonthToken:
        if raw.month == -1:
            sep, before, before_ch = dtstr.get_separator_token(dtfi)
            if sep == TokenType.SEP_End:
                dtok.dtt = MONTH_END
            elif sep == TokenType.SEP_Space:
                dtok.dtt = MONTH_SPACE
            elif sep == TokenType.SEP_Date:
                dtok.dtt = MONTH_DATESEP
            elif sep == TokenType.SEP_Time:
                if not raw.same_separators:
                    result.bad()
                    return False
                dtok.dtt = MONTH_DATESEP
            elif sep == TokenType.SEP_DateOrOffset:
                if STATES[dps][MONTH_DATESEP] == ERROR and STATES[dps][MONTH_SPACE] > ERROR:
                    _restore(dtstr, before, before_ch)
                    dtok.dtt = MONTH_SPACE
                else:
                    dtok.dtt = MONTH_DATESEP
            else:
                result.bad()
                return False
            raw.month = value
        else:
            result.bad()
            return False
    elif token == TokenType.EraToken:
        if result.era != -1:
            result.era = value
            dtok.dtt = ERA
        else:
            result.bad()
            return False
    elif token == TokenType.JapaneseEraToken:
        p.dtfi = datetimeformatinfo._japanese_dtfi()
        result.calendar = p.dtfi.calendar
        if result.era != -1:
            result.era = value
            dtok.dtt = ERA
        else:
            result.bad()
            return False
    elif token == TokenType.TEraToken:
        p.dtfi = datetimeformatinfo._taiwan_dtfi()
        result.calendar = p.dtfi.calendar
        if result.era != -1:
            result.era = value
            dtok.dtt = ERA
        else:
            result.bad()
            return False
    elif token == TokenType.TimeZoneToken:
        if result.flags & TIME_ZONE_USED:
            result.bad()
            return False
        dtok.dtt = TIME_ZONE
        result.flags |= TIME_ZONE_USED | TIME_ZONE_UTC
        result.offset = 0
    elif token == TokenType.EndOfString:
        dtok.dtt = END
    elif token in (TokenType.DateWordToken, TokenType.IgnorableSymbol):
        pass
    elif token in (TokenType.Am, TokenType.Pm):
        if raw.time_mark == TM_NOT_SET:
            raw.time_mark = value
        else:
            result.bad()
            return False
    elif token == TokenType.UnknownToken:
        if _chars.is_letter(dtstr.current):
            result.fail(UNKNOWN_WORD, index=dtstr.index)
            return False
        if dtstr.current in "-+" and not result.flags & TIME_ZONE_USED:
            original = dtstr.index
            ok, offset = _parse_time_zone(dtstr)
            if ok:
                result.offset = offset
                result.flags |= TIME_ZONE_USED
                return True
            dtstr.index = original
        if _verify_valid_punctuation(dtstr):
            return True
        result.bad()
        return False
    return True


def _verify_valid_punctuation(dtstr):
    value = dtstr.value
    ch = value[dtstr.index]
    if ch == "#":
        found_start = found_end = False
        for c in value:
            if c == "#":
                if found_start:
                    if found_end:
                        return False
                    found_end = True
                else:
                    found_start = True
            elif c == "\0":
                if not found_end:
                    return False
            elif not _chars.is_white_space(c):
                if not found_start or found_end:
                    return False
        if not found_end:
            return False
        dtstr.get_next()
        return True
    if ch == "\0":
        if any(c != "\0" for c in value[dtstr.index + 1:]):
            return False
        dtstr.index = len(value)
        return True
    return False


def _order(pattern, letters, limit):
    orders = {letter: -1 for letter in letters}
    count, quote, i = 0, False, 0
    while i < len(pattern) and count < limit:
        ch = pattern[i]
        if ch in "\\%":
            i += 2
            continue
        if ch in "'\"":
            quote = not quote
        if not quote and ch in letters:
            run = 1
            while i + 1 < len(pattern) and pattern[i + 1] == ch:
                i += 1
                run += 1
            if ch != "d" or run <= 2:
                orders[ch] = count
                count += 1
        i += 1
    return orders


def _year_month_day_order(pattern):
    o = _order(pattern, "yMd", 3)
    y, m, d = o["y"], o["M"], o["d"]
    if (y, m, d) == (0, 1, 2):
        return ORDER_YMD
    if (m, d, y) == (0, 1, 2):
        return ORDER_MDY
    if (d, m, y) == (0, 1, 2):
        return ORDER_DMY
    if (y, d, m) == (0, 1, 2):
        return ORDER_YDM
    return -1


def _year_month_order(pattern):
    o = _order(pattern, "yM", 2)
    if (o["y"], o["M"]) == (0, 1):
        return ORDER_YM
    if (o["M"], o["y"]) == (0, 1):
        return ORDER_MY
    return -1


def _month_day_order(pattern):
    o = _order(pattern, "dM", 2)
    if (o["M"], o["d"]) == (0, 1):
        return ORDER_MD
    if (o["d"], o["M"]) == (0, 1):
        return ORDER_DM
    return -1


def _adjust_year(result, year):
    if year < 100:
        try:
            year = result.calendar.to_four_digit_year(year)
        except ArgumentOutOfRangeException:
            return False, -1
    return True, year


def _set_ymd(result, year, month, day):
    if result.calendar._is_valid_day(year, month, day, result.era):
        result.set_date(year, month, day)
        return True
    return False


def _date_time_now(p):
    result = p.result
    if result.flags & (CAPTURE_OFFSET | TIME_ZONE_USED) == CAPTURE_OFFSET | TIME_ZONE_USED:
        return _ticks.from_ticks(_localzone.utc_now_ticks() + result.offset)
    if p.styles & ASSUME_UNIVERSAL:
        return _ticks.from_ticks(_localzone.utc_now_ticks())
    return datetime.now()


def _default_year(p):
    p.result.year = p.result.calendar.get_year(_date_time_now(p))
    p.result.flags |= YEAR_DEFAULT


def _day_of_nn(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    n1, n2 = raw.num[0], raw.num[1]
    _default_year(p)
    order = _month_day_order(dtfi.month_day_pattern)
    if order < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.month_day_pattern)
        return False
    if order == ORDER_MD:
        if _set_ymd(result, result.year, n1, n2):
            result.flags |= HAVE_DATE
            return True
    elif _set_ymd(result, result.year, n2, n1):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _day_of_nnn(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    n1, n2, n3 = raw.num[0], raw.num[1], raw.num[2]
    order = _year_month_day_order(dtfi.short_date_pattern)
    if order < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.short_date_pattern)
        return False
    if order == ORDER_YMD:
        ok, year = _adjust_year(result, n1)
        if ok and _set_ymd(result, year, n2, n3):
            result.flags |= HAVE_DATE
            return True
    elif order == ORDER_MDY:
        ok, year = _adjust_year(result, n3)
        if ok and _set_ymd(result, year, n1, n2):
            result.flags |= HAVE_DATE
            return True
    elif order == ORDER_DMY:
        ok, year = _adjust_year(result, n3)
        if ok and _set_ymd(result, year, n2, n1):
            result.flags |= HAVE_DATE
            return True
    elif order == ORDER_YDM:
        ok, year = _adjust_year(result, n1)
        if ok and _set_ymd(result, year, n3, n2):
            result.flags |= HAVE_DATE
            return True
    result.bad()
    return False


def _day_of_mn(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    month_day = _month_day_order(dtfi.month_day_pattern)
    if month_day < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.month_day_pattern)
        return False
    if month_day == ORDER_DM:
        year_month = _year_month_order(dtfi.year_month_pattern)
        if year_month < 0:
            result.fail(BAD_DATE_PATTERN, dtfi.year_month_pattern)
            return False
        if year_month == ORDER_MY:
            ok, year = _adjust_year(result, raw.num[0])
            if not ok or not _set_ymd(result, year, raw.month, 1):
                result.bad()
                return False
            return True
    _default_year(p)
    if not _set_ymd(result, result.year, raw.month, raw.num[0]):
        result.bad()
        return False
    return True


def _hebrew_day_of_nm(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    month_day = _month_day_order(dtfi.month_day_pattern)
    if month_day < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.month_day_pattern)
        return False
    result.month = raw.month
    if month_day in (ORDER_DM, ORDER_MD):
        if result.calendar._is_valid_day(result.year, result.month, raw.num[0], result.era):
            result.day = raw.num[0]
            return True
    result.bad()
    return False


def _day_of_nm(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    month_day = _month_day_order(dtfi.month_day_pattern)
    if month_day < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.month_day_pattern)
        return False
    if month_day == ORDER_MD:
        year_month = _year_month_order(dtfi.year_month_pattern)
        if year_month < 0:
            result.fail(BAD_DATE_PATTERN, dtfi.year_month_pattern)
            return False
        if year_month == ORDER_YM:
            ok, year = _adjust_year(result, raw.num[0])
            if not ok or not _set_ymd(result, year, raw.month, 1):
                result.bad()
                return False
            return True
    _default_year(p)
    if not _set_ymd(result, result.year, raw.month, raw.num[0]):
        result.bad()
        return False
    return True


def _try_month(result, year_number, day, month):
    ok, year = _adjust_year(result, year_number)
    if ok and result.calendar._is_valid_day(year, month, day, result.era):
        result.set_date(year, month, day)
        result.flags |= HAVE_DATE
        return True
    return False


def _day_of_mnn(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    n1, n2 = raw.num[0], raw.num[1]
    order = _year_month_day_order(dtfi.short_date_pattern)
    if order < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.short_date_pattern)
        return False
    if order == ORDER_MDY:
        if _try_month(result, n2, n1, raw.month) or _try_month(result, n1, n2, raw.month):
            return True
    elif order == ORDER_YMD:
        if _try_month(result, n1, n2, raw.month) or _try_month(result, n2, n1, raw.month):
            return True
    elif order == ORDER_DMY:
        if _try_month(result, n2, n1, raw.month) or _try_month(result, n1, n2, raw.month):
            return True
    result.bad()
    return False


def _day_of_ynn(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    n1, n2 = raw.num[0], raw.num[1]
    if _year_month_day_order(dtfi.short_date_pattern) == ORDER_YDM:
        if _set_ymd(result, raw.year, n2, n1):
            result.flags |= HAVE_DATE
            return True
    elif _set_ymd(result, raw.year, n1, n2):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _day_of_nny(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    n1, n2 = raw.num[0], raw.num[1]
    order = _year_month_day_order(dtfi.short_date_pattern)
    if order < 0:
        result.fail(BAD_DATE_PATTERN, dtfi.short_date_pattern)
        return False
    if order in (ORDER_MDY, ORDER_YMD):
        if _set_ymd(result, raw.year, n1, n2):
            result.flags |= HAVE_DATE
            return True
    elif _set_ymd(result, raw.year, n2, n1):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _day_of_ymn(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    if _set_ymd(result, raw.year, raw.month, raw.num[0]):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _day_of_yn(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    if _set_ymd(result, raw.year, raw.num[0], 1):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _day_of_ym(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_DATE:
        result.bad()
        return False
    if _set_ymd(result, raw.year, raw.month, 1):
        result.flags |= HAVE_DATE
        return True
    result.bad()
    return False


def _adjust_time_mark(dtfi, raw):
    if raw.time_mark == TM_NOT_SET:
        am, pm = dtfi.am_designator, dtfi.pm_designator
        if am is not None and pm is not None:
            if len(am) == 0 and len(pm) != 0:
                raw.time_mark = TM_AM
            if len(pm) == 0 and len(am) != 0:
                raw.time_mark = TM_PM


def _adjust_hour(hour, mark):
    if mark != TM_NOT_SET:
        if mark == TM_AM:
            if hour < 0 or hour > 12:
                return False, hour
            hour = 0 if hour == 12 else hour
        else:
            if hour < 0 or hour > 23:
                return False, hour
            if hour < 12:
                hour += 12
    return True, hour


def _time_of_n(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_TIME or raw.time_mark == TM_NOT_SET:
        result.bad()
        return False
    result.hour = raw.num[0]
    result.flags |= HAVE_TIME
    return True


def _time_of_nn(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_TIME:
        result.bad()
        return False
    result.hour, result.minute = raw.num[0], raw.num[1]
    result.flags |= HAVE_TIME
    return True


def _time_of_nnn(p):
    result, raw = p.result, p.raw
    if result.flags & HAVE_TIME:
        result.bad()
        return False
    result.hour, result.minute, result.second = raw.num[0], raw.num[1], raw.num[2]
    result.flags |= HAVE_TIME
    return True


def _date_of_dsn(p):
    result, raw = p.result, p.raw
    if raw.count != 1 or result.day != -1:
        result.bad()
        return False
    result.day = raw.num[0]
    return True


def _date_of_nds(p):
    result, raw = p.result, p.raw
    if result.month == -1 or result.year != -1:
        result.bad()
        return False
    ok, result.year = _adjust_year(result, raw.num[0])
    if not ok:
        result.bad()
        return False
    result.day = 1
    return True


def _date_of_nnds(p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if result.flags & HAVE_YEAR:
        if not result.flags & HAVE_MONTH and not result.flags & HAVE_DAY:
            ok, result.year = _adjust_year(result, raw.year)
            if ok and _set_ymd(result, result.year, raw.num[0], raw.num[1]):
                return True
    elif result.flags & HAVE_MONTH:
        if not result.flags & HAVE_YEAR and not result.flags & HAVE_DAY:
            order = _year_month_day_order(dtfi.short_date_pattern)
            if order < 0:
                result.fail(BAD_DATE_PATTERN, dtfi.short_date_pattern)
                return False
            if order == ORDER_YMD:
                ok, year = _adjust_year(result, raw.num[0])
                if ok and _set_ymd(result, year, result.month, raw.num[1]):
                    return True
            else:
                ok, year = _adjust_year(result, raw.num[1])
                if ok and _set_ymd(result, year, result.month, raw.num[0]):
                    return True
    result.bad()
    return False


SUFFIXES = {TokenType.SEP_YearSuff: HAVE_YEAR, TokenType.SEP_MonthSuff: HAVE_MONTH, TokenType.SEP_DaySuff: HAVE_DAY,
            TokenType.SEP_HourSuff: HAVE_HOUR, TokenType.SEP_MinuteSuff: HAVE_MINUTE,
            TokenType.SEP_SecondSuff: HAVE_SECOND}


def _date_time_suffix(p):
    result, raw, dtok = p.result, p.raw, p.token
    flag = SUFFIXES.get(dtok.suffix)
    if flag is None:
        return True
    if result.flags & flag:
        return False
    result.flags |= flag
    if flag == HAVE_YEAR:
        result.year = raw.year = dtok.num
    elif flag == HAVE_MONTH:
        result.month = raw.month = dtok.num
    elif flag == HAVE_DAY:
        result.day = dtok.num
    elif flag == HAVE_HOUR:
        result.hour = dtok.num
    elif flag == HAVE_MINUTE:
        result.minute = dtok.num
    else:
        result.second = dtok.num
    return True


def _hebrew_terminal(dps, p):
    result, raw, dtfi = p.result, p.raw, p.dtfi
    if dps == DX_MNN:
        raw.year = raw.num[1]
        ok, raw.year, raw.month = dtfi._year_month_adjustment(raw.year, raw.month, True)
        if not ok:
            result.fail(BAD_DATE_TIME_CALENDAR)
            return False
        if not _day_of_mnn(p):
            return False
    elif dps == DX_YMN:
        ok, raw.year, raw.month = dtfi._year_month_adjustment(raw.year, raw.month, True)
        if not ok:
            result.fail(BAD_DATE_TIME_CALENDAR)
            return False
        if not _day_of_ymn(p):
            return False
    elif dps == DX_NNY:
        if raw.year < 1000:
            raw.year += 5000
        if not _day_of_nny(p):
            return False
        ok, result.year, raw.month = dtfi._year_month_adjustment(result.year, raw.month, True)
        if not ok:
            result.fail(BAD_DATE_TIME_CALENDAR)
            return False
    elif dps in (DX_NM, DX_MN):
        _default_year(p)
        ok, result.year, raw.month = dtfi._year_month_adjustment(result.year, raw.month, True)
        if not ok:
            result.fail(BAD_DATE_TIME_CALENDAR)
            return False
        if not _hebrew_day_of_nm(p):
            return False
    elif dps == DX_YM:
        ok, raw.year, raw.month = dtfi._year_month_adjustment(raw.year, raw.month, True)
        if not ok:
            result.fail(BAD_DATE_TIME_CALENDAR)
            return False
        if not _day_of_ym(p):
            return False
    elif dps == TX_N:
        if not _time_of_n(p):
            return False
    elif dps == TX_NN:
        if not _time_of_nn(p):
            return False
    elif dps == TX_NNN:
        if not _time_of_nnn(p):
            return False
    else:
        result.bad()
        return False
    if dps > ERROR:
        raw.num.clear()
    return True


TERMINALS = {DX_NN: _day_of_nn, DX_NNN: _day_of_nnn, DX_MN: _day_of_mn, DX_NM: _day_of_nm, DX_MNN: _day_of_mnn,
             DX_YNN: _day_of_ynn, DX_NNY: _day_of_nny, DX_YMN: _day_of_ymn, DX_YN: _day_of_yn, DX_YM: _day_of_ym,
             TX_N: _time_of_n, TX_NN: _time_of_nn, TX_NNN: _time_of_nnn, DX_DSN: _date_of_dsn,
             DX_NDS: _date_of_nds, DX_NNDS: _date_of_nnds}


def _terminal(dps, p):
    action = TERMINALS.get(dps)
    if action is not None and not action(p):
        return False
    if dps > ERROR:
        p.raw.num.clear()
    return True


def _parse_digits(dtstr, length):
    lo, hi = (1, 2) if length == 1 else (length, length)
    value, start, count = 0, dtstr.index, 0
    while count < hi:
        if not dtstr.get_next_digit():
            dtstr.index -= 1
            break
        value = value * 10 + dtstr.get_digit()
        count += 1
    if count < lo:
        dtstr.index = start
        return False, value
    return True, value


def _parse_iso8601(p):
    dtstr, raw, result = p.dtstr, p.raw, p.result
    dtstr.index -= 1
    second, part = 0, 0.0
    dtstr.skip_white_spaces()
    ok, hour = _parse_digits(dtstr, 2)
    if not ok:
        result.bad()
        return False
    dtstr.skip_white_spaces()
    if not dtstr.match(TIME_DELIMITER):
        result.bad()
        return False
    dtstr.skip_white_spaces()
    ok, minute = _parse_digits(dtstr, 2)
    if not ok:
        result.bad()
        return False
    dtstr.skip_white_spaces()
    if dtstr.match(TIME_DELIMITER):
        dtstr.skip_white_spaces()
        ok, second = _parse_digits(dtstr, 2)
        if not ok:
            result.bad()
            return False
        if dtstr.match(FRACTION_DOT) or dtstr.match(FRACTION_COMMA):
            ok, part = _parse_fraction(dtstr)
            if not ok:
                result.bad()
                return False
            dtstr.index -= 1
        dtstr.skip_white_spaces()
    if dtstr.get_next():
        ch = dtstr.get_char()
        if ch in "+-":
            result.flags |= TIME_ZONE_USED
            ok, result.offset = _parse_time_zone(dtstr)
            if not ok:
                result.bad()
                return False
            dtstr.index -= 1
        elif ch in "Zz":
            result.flags |= TIME_ZONE_USED | TIME_ZONE_UTC
            result.offset = 0
        else:
            dtstr.index -= 1
        dtstr.skip_white_spaces()
        if dtstr.match("#"):
            if not _verify_valid_punctuation(dtstr):
                result.bad()
                return False
            dtstr.skip_white_spaces()
        if dtstr.match("\0"):
            if not _verify_valid_punctuation(dtstr):
                result.bad()
                return False
        if dtstr.get_next():
            result.bad()
            return False
    value = gregoriancalendar.default_instance()._try_to_date_time(raw.year, raw.num[0], raw.num[1], hour, minute,
                                                                   second, 0, result.era)
    if value is None:
        result.fail(BAD_DATE_TIME_CALENDAR)
        return False
    ticks = _ticks.ticks(value) + round(part * _ticks.PER_SECOND)
    if ticks < MIN_TICKS or ticks > MAX_TICKS:
        result.bad()
        return False
    result.parsed = ticks
    return _time_zone_adjustments(p, False)


def _check_default_date_time(p):
    result, styles = p.result, p.styles
    if result.flags & CAPTURE_OFFSET:
        if ((result.month != -1 or result.day != -1)
                and (result.year == -1 or result.flags & YEAR_DEFAULT) and result.flags & TIME_ZONE_USED):
            result.fail(MISSING_INCOMPLETE_DATE)
            return False
    if result.year == -1 or result.month == -1 or result.day == -1:
        now = _date_time_now(p)
        calendar = result.calendar
        if result.month == -1 and result.day == -1:
            if result.year == -1:
                if styles & NO_CURRENT_DATE_DEFAULT:
                    result.calendar = gregoriancalendar.default_instance()
                    result.year = result.month = result.day = 1
                else:
                    result.year = calendar.get_year(now)
                    result.month = calendar.get_month(now)
                    result.day = calendar.get_day_of_month(now)
            else:
                result.month = result.day = 1
        else:
            if result.year == -1:
                result.year = calendar.get_year(now)
            if result.month == -1:
                result.month = 1
            if result.day == -1:
                result.day = 1
    if result.era == -1:
        result.era = Calendar.current_era
    return True


def _offset_post_processing(p):
    result, styles = p.result, p.styles
    if not result.flags & TIME_ZONE_USED:
        result.offset = 0 if styles & ASSUME_UNIVERSAL else _localzone.local_offset(result.parsed)
    utc = result.parsed - result.offset
    if utc < MIN_TICKS or utc > MAX_TICKS:
        result.fail(UTC_OUT_OF_RANGE)
        return False
    if result.offset < -MAX_OFFSET or result.offset > MAX_OFFSET:
        result.fail(OFFSET_OUT_OF_RANGE)
        return False
    if styles & ADJUST_TO_UNIVERSAL:
        if not result.flags & TIME_ZONE_USED and not styles & ASSUME_UNIVERSAL:
            ok = _to_universal(result)
            result.offset = 0
            return ok
        result.parsed = utc
        result.kind = UTC
        result.offset = 0
    return True


def _to_universal(result):
    ticks = result.parsed - result.offset
    if ticks < 0:
        ticks += _ticks.PER_DAY
    if ticks < MIN_TICKS or ticks > MAX_TICKS:
        result.fail(DATE_OUT_OF_RANGE)
        return False
    result.parsed = ticks
    result.kind = UTC
    return True


def _to_local(result, time_only):
    ticks = result.parsed
    if ticks < _ticks.PER_DAY:
        ticks -= result.offset
        ticks += _localzone.local_offset(_localzone.now_ticks() if time_only else result.parsed)
        if ticks < 0:
            ticks += _ticks.PER_DAY
    else:
        ticks -= result.offset
        if ticks < MIN_TICKS or ticks > MAX_TICKS:
            ticks += _localzone.local_offset(result.parsed)
        else:
            ticks += _localzone.offset_from_utc(ticks)
    if ticks < MIN_TICKS or ticks > MAX_TICKS:
        result.parsed = 0
        result.fail(DATE_OUT_OF_RANGE)
        return False
    result.parsed = ticks
    result.kind = LOCAL
    return True


def _time_zone_adjustments(p, time_only):
    result, styles = p.result, p.styles
    if result.flags & CAPTURE_OFFSET:
        return _offset_post_processing(p)
    if result.offset < -MAX_OFFSET or result.offset > MAX_OFFSET:
        result.fail(OFFSET_OUT_OF_RANGE)
        return False
    if not result.flags & TIME_ZONE_USED:
        if styles & ASSUME_LOCAL:
            if styles & ADJUST_TO_UNIVERSAL:
                result.flags |= TIME_ZONE_USED
                result.offset = _localzone.local_offset(result.parsed)
            else:
                result.kind = LOCAL
                return True
        elif styles & ASSUME_UNIVERSAL:
            if styles & ADJUST_TO_UNIVERSAL:
                result.kind = UTC
                return True
            result.flags |= TIME_ZONE_USED
            result.offset = 0
        else:
            return True
    if styles & ROUNDTRIP_KIND and result.flags & TIME_ZONE_UTC:
        result.kind = UTC
        return True
    if styles & ADJUST_TO_UNIVERSAL:
        return _to_universal(result)
    return _to_local(result, time_only)


def _try_parse(text, dtfi, styles, result):
    if len(text) == 0:
        result.bad()
        return False
    p = _Parse(text, dtfi, styles, result)
    raw, dtok, dtstr = p.raw, p.token, p.dtstr
    dps = BEGIN
    reached = False
    raw.same_separators = dtfi.date_separator == dtfi.time_separator
    result.calendar = dtfi.calendar
    result.era = Calendar.current_era
    dtstr.get_next()
    while True:
        if not _lex(dps, p):
            return False
        if dtok.dtt != UNK:
            if dtok.suffix != TokenType.SEP_Unk:
                if not _date_time_suffix(p):
                    result.bad()
                    return False
                dtok.suffix = TokenType.SEP_Unk
            if dtok.dtt == NUM_LOCAL_TIME_MARK:
                if dps in (D_YNd, D_YN):
                    return _parse_iso8601(p)
                result.bad()
                return False
            if raw.same_separators:
                if dtok.dtt in (YEAR_END, YEAR_SPACE, YEAR_DATESEP):
                    if dps == T_Nt:
                        dps = D_Nd
                    if dps == T_NNt:
                        dps = D_NNd
                at_end = dtstr.at_end()
                if STATES[dps][dtok.dtt] == ERROR or at_end:
                    if dtok.dtt == YEAR_DATESEP:
                        dtok.dtt = YEAR_END if at_end else YEAR_SPACE
                    elif dtok.dtt in (NUM_DATESEP, NUM_TIMESEP):
                        dtok.dtt = NUM_END if at_end else NUM_SPACE
                    elif dtok.dtt == MONTH_DATESEP:
                        dtok.dtt = MONTH_END if at_end else MONTH_SPACE
            dps = STATES[dps][dtok.dtt]
            if dps == ERROR:
                result.bad()
                return False
            if dps > ERROR:
                if p.dtfi._format_flags() & _datewords.USE_HEBREW_PARSING:
                    if not _hebrew_terminal(dps, p):
                        return False
                elif not _terminal(dps, p):
                    return False
                reached = True
                dps = BEGIN
        if dtok.dtt in (END, NUM_END, MONTH_END):
            break
    if not reached:
        result.bad()
        return False
    dtfi = p.dtfi
    _adjust_time_mark(dtfi, raw)
    ok, result.hour = _adjust_hour(result.hour, raw.time_mark)
    if not ok:
        result.bad()
        return False
    time_only = result.year == -1 and result.month == -1 and result.day == -1
    if not _check_default_date_time(p):
        return False
    value = result.calendar._try_to_date_time(result.year, result.month, result.day, result.hour, result.minute,
                                              result.second, 0, result.era)
    if value is None:
        result.fail(BAD_DATE_TIME_CALENDAR)
        return False
    ticks = _ticks.ticks(value)
    if raw.fraction > 0:
        ticks += round(raw.fraction * _ticks.PER_SECOND)
        if ticks < MIN_TICKS or ticks > MAX_TICKS:
            result.bad()
            return False
    if raw.day_of_week != -1 and raw.day_of_week != int(result.calendar.get_day_of_week(_ticks.from_ticks(ticks))):
        result.fail(BAD_DAY_OF_WEEK)
        return False
    result.parsed = ticks
    return _time_zone_adjustments(p, time_only)


def _exception(result):
    if result.failure == BAD_DATE_TIME_CALENDAR:
        calendar = datetimeformatinfo._calendar_name(result.calendar)
        return FormatException(BAD_DATE_TIME_CALENDAR.format(result.argument, calendar))
    if result.failure == UNKNOWN_WORD:
        return FormatException(UNKNOWN_WORD.format(result.argument, result.index))
    return FormatException(result.failure.format(result.argument))


def _run(s, provider, styles, capture):
    result = _Result(s)
    if capture:
        result.flags |= CAPTURE_OFFSET
    dtfi = datetimeformatinfo.DateTimeFormatInfo.get_instance(provider)
    return _try_parse(s, dtfi, styles, result), result


def _date_styles(styles):
    datetimeformatinfo.DateTimeFormatInfo._validate_styles(styles, True)
    return int(styles)


def _offset_styles(styles):
    styles = int(styles)
    both = ASSUME_LOCAL | ASSUME_UNIVERSAL
    if styles & (~VALID_STYLES | NO_CURRENT_DATE_DEFAULT) or styles & both == both:
        message = (INVALID_DATE_TIME_STYLES if styles & ~VALID_STYLES
                   else CONFLICTING_STYLES if styles & both == both else OFFSET_STYLES)
        raise ArgumentException(message, "styles")
    return styles & ~ROUNDTRIP_KIND & ~ASSUME_LOCAL


def _with_offset(ticks, offset):
    minutes = _cs.div(offset, _ticks.PER_MINUTE)
    if minutes * _ticks.PER_MINUTE != offset:
        raise ArgumentException(OFFSET_PRECISION, "offset")
    if minutes < -MAX_OFFSET_MINUTES or minutes > MAX_OFFSET_MINUTES:
        raise ArgumentOutOfRangeException("offset", OFFSET_RANGE)
    if not 0 <= ticks - offset <= MAX_TICKS:
        raise ArgumentOutOfRangeException("offset", UTC_RANGE)
    return _ticks.from_ticks(ticks).replace(tzinfo=timezone(timedelta(minutes=minutes)))


class DateTimeParse:

    @staticmethod
    def parse(s, provider=None, styles=DateTimeStyles.None_):
        styles = _date_styles(styles)
        if s is None:
            raise ArgumentNullException("s")
        ok, result = _run(s, provider, styles, False)
        if not ok:
            raise _exception(result)
        return _ticks.from_ticks(result.parsed)

    @staticmethod
    def try_parse(s, provider=None, styles=DateTimeStyles.None_):
        ok, value, _ = DateTimeParse._try_parse_kind(s, provider, styles)
        return ok, value

    @staticmethod
    def _try_parse_kind(s, provider=None, styles=DateTimeStyles.None_):
        styles = _date_styles(styles)
        if s is None:
            return False, _ticks.MIN_VALUE, UNSPECIFIED
        ok, result = _run(s, provider, styles, False)
        if not ok:
            return False, _ticks.MIN_VALUE, UNSPECIFIED
        return True, _ticks.from_ticks(result.parsed), result.kind

    @staticmethod
    def parse_offset(s, provider=None, styles=DateTimeStyles.None_):
        styles = _offset_styles(styles)
        if s is None:
            raise ArgumentNullException("input")
        ok, result = _run(s, provider, styles, True)
        if not ok:
            raise _exception(result)
        return _with_offset(result.parsed, result.offset)

    @staticmethod
    def try_parse_offset(s, provider=None, styles=DateTimeStyles.None_):
        styles = _offset_styles(styles)
        failed = _ticks.MIN_VALUE.replace(tzinfo=timezone.utc)
        if s is None:
            return False, failed
        ok, result = _run(s, provider, styles, True)
        if not ok:
            return False, failed
        return True, _with_offset(result.parsed, result.offset)
