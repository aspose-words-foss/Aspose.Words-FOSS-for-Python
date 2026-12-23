from __future__ import annotations
from dotnet.exceptions import ArgumentOutOfRangeException

from dotnet.globalization.calendar import Calendar
from dotnet.globalization.gregoriancalendartypes import GregorianCalendarTypes
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _cs
    from dotnet.globalization import _errors
    from dotnet.globalization import _ticks
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    _ticks = _lazy_import(globals(), '_ticks', 'dotnet.globalization', '_ticks')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

MAX_YEAR = 9999
DEFAULT_TWO_DIGIT_YEAR_MAX = 2049


class GregorianCalendar(Calendar):

    ad_era = 1

    def __init__(self, type=GregorianCalendarTypes.Localized):
        super().__init__()
        if type < GregorianCalendarTypes.Localized or type > GregorianCalendarTypes.TransliteratedFrench:
            raise _errors.out_of_range("type", GregorianCalendarTypes(type), GregorianCalendarTypes.Localized,
                                       GregorianCalendarTypes.TransliteratedFrench)
        self._type = GregorianCalendarTypes(type)

    @property
    def min_supported_date_time(self):
        return _ticks.MIN_VALUE

    @property
    def max_supported_date_time(self):
        return _ticks.MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.SolarCalendar

    @property
    def calendar_type(self):
        return self._type

    @calendar_type.setter
    def calendar_type(self, value):
        self._verify_writable()
        if value < GregorianCalendarTypes.Localized or value > GregorianCalendarTypes.TransliteratedFrench:
            raise _errors.out_of_range("value", GregorianCalendarTypes(value), GregorianCalendarTypes.Localized,
                                       GregorianCalendarTypes.TransliteratedFrench)
        self._type = GregorianCalendarTypes(value)

    def _id(self):
        return int(self._type)

    @staticmethod
    def _check_era(era):
        if era != Calendar.current_era and era != GregorianCalendar.ad_era:
            raise _errors.invalid_era(era)

    @staticmethod
    def _check_year(year):
        if year < 1 or year > MAX_YEAR:
            raise _errors.out_of_range("year", year, 1, MAX_YEAR)

    def add_months(self, time, months):
        if months < -120000 or months > 120000:
            raise _errors.out_of_range("months", months, -120000, 120000)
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
        ticks = _ticks.date_to_ticks(y, m, d) + _ticks.ticks(time) % _ticks.PER_DAY
        self._check_add_result(ticks, self.min_supported_date_time, self.max_supported_date_time)
        return _ticks.from_ticks(ticks)

    def add_years(self, time, years):
        return self.add_months(time, years * 12)

    def get_day_of_month(self, time):
        return time.day

    def get_day_of_week(self, time):
        return DayOfWeek(_ticks.day_of_week(time))

    def get_day_of_year(self, time):
        return _ticks.day_of_year(time)

    def get_days_in_month(self, year, month, era=0):
        self._check_era(era)
        if month < 1 or month > 12:
            raise ArgumentOutOfRangeException("month", month, _errors.MONTH)
        return _ticks.days_in_month(year, month)

    def get_days_in_year(self, year, era=0):
        self._check_era(era)
        return 366 if _ticks.is_leap_year(year) else 365

    def get_era(self, time):
        return self.ad_era

    @property
    def eras(self):
        return [self.ad_era]

    def get_month(self, time):
        return time.month

    def get_months_in_year(self, year, era=0):
        self._check_era(era)
        self._check_year(year)
        return 12

    def get_year(self, time):
        return time.year

    def _is_valid_year(self, year, era):
        return 1 <= year <= MAX_YEAR

    def _is_valid_day(self, year, month, day, era):
        if (era != self.current_era and era != self.ad_era) or not 1 <= year <= MAX_YEAR or not 1 <= month <= 12 or day < 1:
            return False
        days = _ticks.DAYS_TO_MONTH_366 if _ticks.leap(year) else _ticks.DAYS_TO_MONTH_365
        return day <= days[month] - days[month - 1]

    def is_leap_day(self, year, month, day, era=0):
        if month < 1 or month > 12:
            raise _errors.out_of_range("month", month, 1, 12)
        self._check_era(era)
        self._check_year(year)
        days = self.get_days_in_month(year, month)
        if day < 1 or day > days:
            raise _errors.out_of_range("day", day, 1, days)
        return _ticks.leap(year) and month == 2 and day == 29

    def get_leap_month(self, year, era=0):
        self._check_era(era)
        self._check_year(year)
        return 0

    def is_leap_month(self, year, month, era=0):
        self._check_era(era)
        self._check_year(year)
        if month < 1 or month > 12:
            raise _errors.out_of_range("month", month, 1, 12)
        return False

    def is_leap_year(self, year, era=0):
        self._check_era(era)
        return _ticks.is_leap_year(year)

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        self._check_era(era)
        return _ticks.new(year, month, day, hour, minute, second, millisecond)

    def _try_to_date_time(self, year, month, day, hour, minute, second, millisecond, era):
        if era != self.current_era and era != self.ad_era:
            return None
        try:
            return _ticks.new(year, month, day, hour, minute, second, millisecond)
        except ArgumentOutOfRangeException:
            return None

    @property
    def two_digit_year_max(self):
        if self._two_digit_year_max == -1:
            self._two_digit_year_max = DEFAULT_TWO_DIGIT_YEAR_MAX
        return self._two_digit_year_max

    @two_digit_year_max.setter
    def two_digit_year_max(self, value):
        self._verify_writable()
        if value < 99 or value > MAX_YEAR:
            raise _errors.out_of_range("value", value, 99, MAX_YEAR)
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        if year > MAX_YEAR:
            raise _errors.greater("year", year, MAX_YEAR)
        return super().to_four_digit_year(year)



_default = None


def default_instance():
    global _default
    if _default is None:
        _default = GregorianCalendar()
    return _default
