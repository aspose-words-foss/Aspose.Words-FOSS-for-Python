from __future__ import annotations

from dotnet.globalization import _ticks
from dotnet.globalization._gregorianhelper import INTERNAL
from dotnet.globalization.calendar import Calendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import _cs
    from dotnet.globalization import _errors
    from dotnet.globalization._gregorianhelper import DAY
    from dotnet.globalization._gregorianhelper import calendar_range
    from dotnet.globalization._gregorianhelper import date_time
    from dotnet.globalization._gregorianhelper import month_error
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    DAY = _lazy_import(globals(), 'DAY', 'dotnet.globalization._gregorianhelper', 'DAY')
    calendar_range = _lazy_import(globals(), 'calendar_range', 'dotnet.globalization._gregorianhelper', 'calendar_range')
    date_time = _lazy_import(globals(), 'date_time', 'dotnet.globalization._gregorianhelper', 'date_time')
    month_error = _lazy_import(globals(), 'month_error', 'dotnet.globalization._gregorianhelper', 'month_error')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

DATE_PART_YEAR = 0
DATE_PART_DAY_OF_YEAR = 1
DATE_PART_MONTH = 2
DATE_PART_DAY = 3
MIN_ADVANCED_HIJRI = -2
MAX_ADVANCED_HIJRI = 2
HIJRI_MONTH_DAYS = (0, 30, 59, 89, 118, 148, 177, 207, 236, 266, 295, 325, 355)
MAX_CALENDAR_YEAR = 9666
MAX_CALENDAR_MONTH = 4
DEFAULT_TWO_DIGIT_YEAR_MAX = 1451
UNSET = -2147483648
BOUNDS = "Argument must be between {0} and {1}."
MIN_VALUE = _ticks.new(622, 7, 18)
MAX_VALUE = _ticks.MAX_VALUE
MIN_TICKS = _ticks.ticks(MIN_VALUE)


class HijriCalendar(Calendar):

    hijri_era = 1
    _ID = 6

    def __init__(self):
        super().__init__()
        self._hijri_advance = UNSET

    @property
    def min_supported_date_time(self):
        return MIN_VALUE

    @property
    def max_supported_date_time(self):
        return MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.LunarCalendar

    @property
    def _days_in_year_before_min_supported_year(self):
        return 354

    def _absolute_date(self, y, m, d):
        return self._days_up_to_year(y) + HIJRI_MONTH_DAYS[m - 1] + d - 1 - self.hijri_adjustment

    def _days_up_to_year(self, year):
        years_30 = _cs.div(year - 1, 30) * 30
        left = year - years_30 - 1
        days = _cs.div(years_30 * 10631, 30) + 227013
        while left > 0:
            days += 354 + (1 if self.is_leap_year(left, self.current_era) else 0)
            left -= 1
        return days

    @property
    def hijri_adjustment(self):
        if self._hijri_advance == UNSET:
            self._hijri_advance = 0
        return self._hijri_advance

    @hijri_adjustment.setter
    def hijri_adjustment(self, value):
        if value < MIN_ADVANCED_HIJRI or value > MAX_ADVANCED_HIJRI:
            raise ArgumentOutOfRangeException("value", value, BOUNDS.format(MIN_ADVANCED_HIJRI, MAX_ADVANCED_HIJRI))
        self._verify_writable()
        self._hijri_advance = value

    @staticmethod
    def _check_ticks(ticks):
        if ticks < MIN_TICKS or ticks > _ticks.MAX_TICKS:
            raise ArgumentOutOfRangeException("time", ticks, calendar_range(MIN_VALUE, MAX_VALUE))

    @staticmethod
    def _check_era(era):
        if era != Calendar.current_era and era != HijriCalendar.hijri_era:
            raise _errors.invalid_era(era)

    @staticmethod
    def _check_year(year, era):
        HijriCalendar._check_era(era)
        if year < 1 or year > MAX_CALENDAR_YEAR:
            raise ArgumentOutOfRangeException("year", _errors.RANGE.format(1, MAX_CALENDAR_YEAR))

    @staticmethod
    def _check_year_month(year, month, era):
        HijriCalendar._check_year(year, era)
        if year == MAX_CALENDAR_YEAR and month > MAX_CALENDAR_MONTH:
            raise _errors.out_of_range("month", month, 1, MAX_CALENDAR_MONTH)
        if month < 1 or month > 12:
            raise month_error(month)

    def _date_part(self, ticks, part):
        self._check_ticks(ticks)
        num_days = ticks // _ticks.PER_DAY + 1
        num_days += self.hijri_adjustment
        year = _cs.div((num_days - 227013) * 30, 10631) + 1
        days_to_year = self._days_up_to_year(year)
        days_of_year = self.get_days_in_year(year, self.current_era)
        if num_days < days_to_year:
            days_to_year -= days_of_year
            year -= 1
        elif num_days == days_to_year:
            year -= 1
            days_to_year -= self.get_days_in_year(year, self.current_era)
        elif num_days > days_to_year + days_of_year:
            days_to_year += days_of_year
            year += 1
        if part == DATE_PART_YEAR:
            return year
        month = 1
        num_days -= days_to_year
        if part == DATE_PART_DAY_OF_YEAR:
            return num_days
        while month <= 12 and num_days > HIJRI_MONTH_DAYS[month - 1]:
            month += 1
        month -= 1
        if part == DATE_PART_MONTH:
            return month
        day = num_days - HIJRI_MONTH_DAYS[month - 1]
        if part == DATE_PART_DAY:
            return day
        raise InvalidOperationException(INTERNAL)

    def add_months(self, time, months):
        if months < -120000 or months > 120000:
            raise _errors.out_of_range("months", months, -120000, 120000)
        ticks = _ticks.ticks(time)
        y = self._date_part(ticks, DATE_PART_YEAR)
        m = self._date_part(ticks, DATE_PART_MONTH)
        d = self._date_part(ticks, DATE_PART_DAY)
        i = m - 1 + months
        if i >= 0:
            m = i % 12 + 1
            y += i // 12
        else:
            m = 12 + _cs.rem(i + 1, 12)
            y += _cs.div(i - 11, 12)
        days = self.get_days_in_month(y, m)
        if d > days:
            d = days
        result = self._absolute_date(y, m, d) * _ticks.PER_DAY + ticks % _ticks.PER_DAY
        self._check_add_result(result, self.min_supported_date_time, self.max_supported_date_time)
        return _ticks.from_ticks(result)

    def add_years(self, time, years):
        return self.add_months(time, years * 12)

    def get_day_of_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_DAY)

    def get_day_of_week(self, time):
        return DayOfWeek(_ticks.day_of_week(time))

    def get_day_of_year(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_DAY_OF_YEAR)

    def get_days_in_month(self, year, month, era=0):
        self._check_year_month(year, month, era)
        if month == 12:
            return 30 if self.is_leap_year(year, self.current_era) else 29
        return 30 if month % 2 == 1 else 29

    def get_days_in_year(self, year, era=0):
        self._check_year(year, era)
        return 355 if self.is_leap_year(year, self.current_era) else 354

    def get_era(self, time):
        self._check_ticks(_ticks.ticks(time))
        return self.hijri_era

    @property
    def eras(self):
        return [self.hijri_era]

    def get_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_MONTH)

    def get_months_in_year(self, year, era=0):
        self._check_year(year, era)
        return 12

    def get_year(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_YEAR)

    def is_leap_day(self, year, month, day, era=0):
        days = self.get_days_in_month(year, month, era)
        if day < 1 or day > days:
            raise ArgumentOutOfRangeException("day", day, DAY.format(days, month))
        return self.is_leap_year(year, era) and month == 12 and day == 30

    def get_leap_month(self, year, era=0):
        self._check_year(year, era)
        return 0

    def is_leap_month(self, year, month, era=0):
        self._check_year_month(year, month, era)
        return False

    def is_leap_year(self, year, era=0):
        self._check_year(year, era)
        return (year * 11 + 14) % 30 < 11

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        days = self.get_days_in_month(year, month, era)
        if day < 1 or day > days:
            raise ArgumentOutOfRangeException("day", day, DAY.format(days, month))
        date = self._absolute_date(year, month, day)
        if date < 0:
            raise ArgumentOutOfRangeException(None, _errors.BAD_DATE)
        return date_time(date * _ticks.PER_DAY + _ticks.time_to_ticks(hour, minute, second, millisecond))

    @property
    def two_digit_year_max(self):
        if self._two_digit_year_max == -1:
            self._two_digit_year_max = DEFAULT_TWO_DIGIT_YEAR_MAX
        return self._two_digit_year_max

    @two_digit_year_max.setter
    def two_digit_year_max(self, value):
        self._verify_writable()
        if value < 99 or value > MAX_CALENDAR_YEAR:
            raise _errors.out_of_range("value", value, 99, MAX_CALENDAR_YEAR)
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        if year < 100:
            return super().to_four_digit_year(year)
        if year > MAX_CALENDAR_YEAR:
            raise _errors.out_of_range("year", year, 1, MAX_CALENDAR_YEAR)
        return year
