from __future__ import annotations

from dotnet.globalization.calendar import Calendar
from dotnet.globalization.gregoriancalendar import GregorianCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import _cs
    from dotnet.globalization import _dates
    from dotnet.globalization import _errors
    from dotnet.globalization import _ticks
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')
    _dates = _lazy_import(globals(), '_dates', 'dotnet.globalization', '_dates')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    _ticks = _lazy_import(globals(), '_ticks', 'dotnet.globalization', '_ticks')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

NEED_NON_NEGATIVE = "Non-negative number required."
OUT_OF_ERA = "Time value was out of era range."
NO_ERA = "No Era was supplied."
BAD_TICKS = "Ticks must be between DateTime.MinValue.Ticks and DateTime.MaxValue.Ticks."
DAY = "Day must be between 1 and {0} for month {1}."
INTERNAL = "Internal Error in DateTime and Calendar operations."


def calendar_range(min_value, max_value):
    return _errors.CALENDAR_RANGE.format(_dates.invariant(min_value), _dates.invariant(max_value))


def date_time(ticks):
    if ticks < _ticks.MIN_TICKS or ticks > _ticks.MAX_TICKS:
        raise ArgumentOutOfRangeException("ticks", BAD_TICKS)
    return _ticks.from_ticks(ticks)


def month_error(month):
    return ArgumentOutOfRangeException("month", month, _errors.MONTH)


def non_zero(param, value):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be a non-negative and non-zero value.")


class EraInfo:

    def __init__(self, era, start_year, start_month, start_day, year_offset, min_era_year, max_era_year,
                 era_name=None, abbrev_era_name=None, english_era_name=None):
        self.era = era
        self.ticks = _ticks.date_to_ticks(start_year, start_month, start_day)
        self.year_offset = year_offset
        self.min_era_year = min_era_year
        self.max_era_year = max_era_year
        self.era_name = era_name
        self.abbrev_era_name = abbrev_era_name
        self.english_era_name = english_era_name


class GregorianCalendarHelper:

    def __init__(self, cal, era_info):
        self._cal = cal
        self._era_info = era_info
        self.max_year = era_info[0].max_era_year
        self._min_year = era_info[0].min_era_year
        self._min_ticks = _ticks.ticks(cal.min_supported_date_time)
        self._max_ticks = _ticks.ticks(cal.max_supported_date_time)

    def _year_offset(self, year, era, throw):
        if year < 0:
            if throw:
                raise ArgumentOutOfRangeException("year", NEED_NON_NEGATIVE)
            return -1
        if era == Calendar.current_era:
            era = self._cal._current_era_value()
        eras = self._era_info
        for i, info in enumerate(eras):
            if era == info.era:
                if year >= info.min_era_year:
                    if year <= info.max_era_year:
                        return info.year_offset
                    remaining = year - info.max_era_year
                    for j in range(i - 1, -1, -1):
                        if remaining <= eras[j].max_era_year:
                            return info.year_offset
                        remaining -= eras[j].max_era_year
                if throw:
                    message = _errors.RANGE.format(info.min_era_year, info.max_era_year)
                    raise ArgumentOutOfRangeException("year", message)
                break
        if throw:
            raise ArgumentOutOfRangeException("era", _errors.INVALID_ERA)
        return -1

    def gregorian_year(self, year, era):
        return self._year_offset(year, era, True) + year

    def is_valid_year(self, year, era):
        return self._year_offset(year, era, False) >= 0

    def check_ticks_range(self, ticks):
        if ticks < self._min_ticks or ticks > self._max_ticks:
            raise ArgumentOutOfRangeException(
                "time", calendar_range(self._cal.min_supported_date_time, self._cal.max_supported_date_time))

    def add_months(self, time, months):
        if months < -120000 or months > 120000:
            raise ArgumentOutOfRangeException("months", _errors.RANGE.format(-120000, 120000))
        ticks = _ticks.ticks(time)
        self.check_ticks_range(ticks)
        y, m, d = time.year, time.month, time.day
        i = m - 1 + months
        if i >= 0:
            m = i % 12 + 1
            y += i // 12
        else:
            m = 12 + _cs.rem(i + 1, 12)
            y += _cs.div(i - 11, 12)
        days = _ticks.DAYS_TO_MONTH_366 if _ticks.leap(y) else _ticks.DAYS_TO_MONTH_365
        d = min(d, days[m] - days[m - 1])
        result = _ticks.date_to_ticks(y, m, d) + ticks % _ticks.PER_DAY
        Calendar._check_add_result(result, self._cal.min_supported_date_time, self._cal.max_supported_date_time)
        return _ticks.from_ticks(result)

    def add_years(self, time, years):
        return self.add_months(time, years * 12)

    def get_day_of_month(self, time):
        self.check_ticks_range(_ticks.ticks(time))
        return time.day

    def get_day_of_week(self, time):
        self.check_ticks_range(_ticks.ticks(time))
        return DayOfWeek(_ticks.day_of_week(time))

    def get_day_of_year(self, time):
        self.check_ticks_range(_ticks.ticks(time))
        return _ticks.day_of_year(time)

    def get_days_in_month(self, year, month, era):
        year = self.gregorian_year(year, era)
        if month < 1 or month > 12:
            raise month_error(month)
        days = _ticks.DAYS_TO_MONTH_366 if _ticks.leap(year) else _ticks.DAYS_TO_MONTH_365
        return days[month] - days[month - 1]

    def get_days_in_year(self, year, era):
        year = self.gregorian_year(year, era)
        return 366 if _ticks.leap(year) else 365

    def get_era(self, time):
        ticks = _ticks.ticks(time)
        for info in self._era_info:
            if ticks >= info.ticks:
                return info.era
        raise ArgumentOutOfRangeException("time", OUT_OF_ERA)

    @property
    def eras(self):
        return [info.era for info in self._era_info]

    def get_month(self, time):
        self.check_ticks_range(_ticks.ticks(time))
        return time.month

    def get_months_in_year(self, year, era):
        self.validate_year_in_era(year, era)
        return 12

    def get_year(self, time):
        ticks = _ticks.ticks(time)
        self.check_ticks_range(ticks)
        for info in self._era_info:
            if ticks >= info.ticks:
                return time.year - info.year_offset
        raise ArgumentException(NO_ERA)

    def is_leap_day(self, year, month, day, era):
        if day < 1 or day > self.get_days_in_month(year, month, era):
            raise ArgumentOutOfRangeException("day", _errors.RANGE.format(1, self.get_days_in_month(year, month, era)))
        if not self.is_leap_year(year, era):
            return False
        return month == 2 and day == 29

    def validate_year_in_era(self, year, era):
        self._year_offset(year, era, True)

    def get_leap_month(self, year, era):
        self.validate_year_in_era(year, era)
        return 0

    def is_leap_month(self, year, month, era):
        self.validate_year_in_era(year, era)
        if month < 1 or month > 12:
            raise ArgumentOutOfRangeException("month", _errors.RANGE.format(1, 12))
        return False

    def is_leap_year(self, year, era):
        return _ticks.leap(self.gregorian_year(year, era))

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era):
        year = self.gregorian_year(year, era)
        ticks = _ticks.date_to_ticks(year, month, day) + _ticks.time_to_ticks(hour, minute, second, millisecond)
        self.check_ticks_range(ticks)
        return _ticks.from_ticks(ticks)

    def get_week_of_year(self, time, rule, first_day_of_week):
        self.check_ticks_range(_ticks.ticks(time))
        return _DEFAULT.get_week_of_year(time, rule, first_day_of_week)

    def to_four_digit_year(self, year, two_digit_year_max):
        if year < 0:
            raise _errors.negative("year", year)
        if year < 100:
            return (two_digit_year_max // 100 - (1 if year > two_digit_year_max % 100 else 0)) * 100 + year
        if year < self._min_year or year > self.max_year:
            raise ArgumentOutOfRangeException("year", _errors.RANGE.format(self._min_year, self.max_year))
        return year


class HelperCalendar(Calendar):

    _ERAS = ()
    _DEFAULT_TWO_DIGIT_YEAR_MAX = 99

    def __init__(self):
        super().__init__()
        self._helper = GregorianCalendarHelper(self, self._ERAS)

    def add_months(self, time, months):
        return self._helper.add_months(time, months)

    def add_years(self, time, years):
        return self._helper.add_years(time, years)

    def get_days_in_month(self, year, month, era=0):
        return self._helper.get_days_in_month(year, month, era)

    def get_days_in_year(self, year, era=0):
        return self._helper.get_days_in_year(year, era)

    def get_day_of_month(self, time):
        return self._helper.get_day_of_month(time)

    def get_day_of_week(self, time):
        return self._helper.get_day_of_week(time)

    def get_day_of_year(self, time):
        return self._helper.get_day_of_year(time)

    def get_months_in_year(self, year, era=0):
        return self._helper.get_months_in_year(year, era)

    def get_week_of_year(self, time, rule, first_day_of_week):
        return self._helper.get_week_of_year(time, rule, first_day_of_week)

    def get_era(self, time):
        return self._helper.get_era(time)

    def get_month(self, time):
        return self._helper.get_month(time)

    def get_year(self, time):
        return self._helper.get_year(time)

    def is_leap_day(self, year, month, day, era=0):
        return self._helper.is_leap_day(year, month, day, era)

    def is_leap_year(self, year, era=0):
        return self._helper.is_leap_year(year, era)

    def get_leap_month(self, year, era=0):
        return self._helper.get_leap_month(year, era)

    def is_leap_month(self, year, month, era=0):
        return self._helper.is_leap_month(year, month, era)

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        return self._helper.to_date_time(year, month, day, hour, minute, second, millisecond, era)

    @property
    def eras(self):
        return self._helper.eras

    @property
    def two_digit_year_max(self):
        if self._two_digit_year_max == -1:
            self._two_digit_year_max = self._DEFAULT_TWO_DIGIT_YEAR_MAX
        return self._two_digit_year_max

    @two_digit_year_max.setter
    def two_digit_year_max(self, value):
        self._verify_writable()
        if value < 99 or value > self._helper.max_year:
            raise _errors.out_of_range("value", value, 99, self._helper.max_year)
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        return self._helper.to_four_digit_year(year, self.two_digit_year_max)


_DEFAULT = GregorianCalendar()
