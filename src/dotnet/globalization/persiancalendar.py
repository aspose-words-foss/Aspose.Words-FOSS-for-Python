from __future__ import annotations
import math


from dotnet.globalization import _ticks
from dotnet.globalization._gregorianhelper import INTERNAL
from dotnet.globalization.calendar import Calendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import _calendrical
    from dotnet.globalization import _cs
    from dotnet.globalization import _dates
    from dotnet.globalization import _errors
    from dotnet.globalization._gregorianhelper import DAY
    from dotnet.globalization._gregorianhelper import date_time
    from dotnet.globalization._gregorianhelper import month_error
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    _calendrical = _lazy_import(globals(), '_calendrical', 'dotnet.globalization', '_calendrical')
    _cs = _lazy_import(globals(), '_cs', 'dotnet.globalization', '_cs')
    _dates = _lazy_import(globals(), '_dates', 'dotnet.globalization', '_dates')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    DAY = _lazy_import(globals(), 'DAY', 'dotnet.globalization._gregorianhelper', 'DAY')
    date_time = _lazy_import(globals(), 'date_time', 'dotnet.globalization._gregorianhelper', 'date_time')
    month_error = _lazy_import(globals(), 'month_error', 'dotnet.globalization._gregorianhelper', 'month_error')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

APPROXIMATE_HALF_YEAR = 180
DATE_PART_YEAR = 0
DATE_PART_DAY_OF_YEAR = 1
DATE_PART_MONTH = 2
DATE_PART_DAY = 3
MONTHS_PER_YEAR = 12
DAYS_TO_MONTH = (0, 31, 62, 93, 124, 155, 186, 216, 246, 276, 306, 336, 366)
MAX_CALENDAR_YEAR = 9378
MAX_CALENDAR_MONTH = 10
MAX_CALENDAR_DAY = 13
DEFAULT_TWO_DIGIT_YEAR_MAX = 1410
MIN_VALUE = _ticks.new(622, 3, 22)
MAX_VALUE = _ticks.MAX_VALUE
MIN_TICKS = _ticks.ticks(MIN_VALUE)
PERSIAN_EPOCH = MIN_TICKS // _ticks.PER_DAY


def _absolute_date(year, month, day):
    if year < 1 or year > MAX_CALENDAR_YEAR or month < 1 or month > 12:
        raise ArgumentOutOfRangeException(None, _errors.BAD_DATE)
    ordinal_day = _days_in_previous_months(month) + day - 1
    approximate = int(_calendrical.MEAN_TROPICAL_YEAR_IN_DAYS * (year - 1))
    start = _calendrical.persian_new_year_on_or_before(PERSIAN_EPOCH + approximate + APPROXIMATE_HALF_YEAR)
    return start + ordinal_day


def _month_from_ordinal_day(ordinal_day):
    index = 0
    while ordinal_day > DAYS_TO_MONTH[index]:
        index += 1
    return index


def _days_in_previous_months(month):
    return DAYS_TO_MONTH[month - 1]


class PersianCalendar(Calendar):

    persian_era = 1
    _ID = 22

    @property
    def min_supported_date_time(self):
        return MIN_VALUE

    @property
    def max_supported_date_time(self):
        return MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.SolarCalendar

    def _base_id(self):
        return 1

    @staticmethod
    def _check_ticks(ticks):
        if ticks < MIN_TICKS or ticks > _ticks.MAX_TICKS:
            raise ArgumentOutOfRangeException(
                "time", ticks, _errors.CALENDAR_RANGE.format(_dates.general(MIN_VALUE), _dates.general(MAX_VALUE)))

    @staticmethod
    def _check_era(era):
        if era != Calendar.current_era and era != PersianCalendar.persian_era:
            raise _errors.invalid_era(era)

    @staticmethod
    def _check_year(year, era):
        PersianCalendar._check_era(era)
        if year < 1 or year > MAX_CALENDAR_YEAR:
            raise _errors.out_of_range("year", year, 1, MAX_CALENDAR_YEAR)

    @staticmethod
    def _check_year_month(year, month, era):
        PersianCalendar._check_year(year, era)
        if year == MAX_CALENDAR_YEAR and month > MAX_CALENDAR_MONTH:
            raise _errors.out_of_range("month", month, 1, MAX_CALENDAR_MONTH)
        if month < 1 or month > 12:
            raise month_error(month)

    def _year(self, ticks):
        self._check_ticks(ticks)
        num_days = ticks // _ticks.PER_DAY + 1
        start = _calendrical.persian_new_year_on_or_before(num_days)
        return int(math.floor((start - PERSIAN_EPOCH) / _calendrical.MEAN_TROPICAL_YEAR_IN_DAYS + 0.5)) + 1, num_days

    def _ordinal_day(self, year, num_days):
        first = _ticks.ticks(self.to_date_time(year, 1, 1, 0, 0, 0, 0, 1))
        return num_days - _calendrical.number_of_days(first)

    def _date_part(self, ticks, part):
        year, num_days = self._year(ticks)
        if part == DATE_PART_YEAR:
            return year
        ordinal_day = self._ordinal_day(year, num_days)
        if part == DATE_PART_DAY_OF_YEAR:
            return ordinal_day
        month = _month_from_ordinal_day(ordinal_day)
        if part == DATE_PART_MONTH:
            return month
        day = ordinal_day - _days_in_previous_months(month)
        if part == DATE_PART_DAY:
            return day
        raise InvalidOperationException(INTERNAL)

    def _get_date(self, ticks):
        year, num_days = self._year(ticks)
        ordinal_day = self._ordinal_day(year, num_days)
        month = _month_from_ordinal_day(ordinal_day)
        return year, month, ordinal_day - _days_in_previous_months(month)

    def add_months(self, time, months):
        if months < -120000 or months > 120000:
            raise _errors.out_of_range("months", months, -120000, 120000)
        ticks = _ticks.ticks(time)
        y, m, d = self._get_date(ticks)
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
        result = _absolute_date(y, m, d) * _ticks.PER_DAY + ticks % _ticks.PER_DAY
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
        if month == MAX_CALENDAR_MONTH and year == MAX_CALENDAR_YEAR:
            return MAX_CALENDAR_DAY
        days = DAYS_TO_MONTH[month] - DAYS_TO_MONTH[month - 1]
        if month == MONTHS_PER_YEAR and not self.is_leap_year(year):
            days -= 1
        return days

    def get_days_in_year(self, year, era=0):
        self._check_year(year, era)
        if year == MAX_CALENDAR_YEAR:
            return DAYS_TO_MONTH[MAX_CALENDAR_MONTH - 1] + MAX_CALENDAR_DAY
        return 366 if self.is_leap_year(year, self.current_era) else 365

    def get_era(self, time):
        self._check_ticks(_ticks.ticks(time))
        return self.persian_era

    @property
    def eras(self):
        return [self.persian_era]

    def get_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_MONTH)

    def get_months_in_year(self, year, era=0):
        self._check_year(year, era)
        if year == MAX_CALENDAR_YEAR:
            return MAX_CALENDAR_MONTH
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
        if year == MAX_CALENDAR_YEAR:
            return False
        return _absolute_date(year + 1, 1, 1) - _absolute_date(year, 1, 1) == 366

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        days = self.get_days_in_month(year, month, era)
        if day < 1 or day > days:
            raise ArgumentOutOfRangeException("day", day, DAY.format(days, month))
        date = _absolute_date(year, month, day)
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
