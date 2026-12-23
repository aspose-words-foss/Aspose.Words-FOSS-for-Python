from __future__ import annotations
from dotnet.exceptions import ArgumentException

from dotnet.globalization import _ticks
from dotnet.globalization._gregorianhelper import INTERNAL
from dotnet.globalization.calendar import Calendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import _errors
    from dotnet.globalization._gregorianhelper import calendar_range
    from dotnet.globalization._gregorianhelper import month_error
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    calendar_range = _lazy_import(globals(), 'calendar_range', 'dotnet.globalization._gregorianhelper', 'calendar_range')
    month_error = _lazy_import(globals(), 'month_error', 'dotnet.globalization._gregorianhelper', 'month_error')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')

DATE_PART_YEAR = 0
DATE_PART_MONTH = 2
DATE_PART_DAY = 3
HEBREW_YEAR_OF_1_AD = 3760
FIRST_GREGORIAN_TABLE_YEAR = 1583
LAST_GREGORIAN_TABLE_YEAR = 2239
TABLE_SIZE = LAST_GREGORIAN_TABLE_YEAR - FIRST_GREGORIAN_TABLE_YEAR
MIN_HEBREW_YEAR = HEBREW_YEAR_OF_1_AD + FIRST_GREGORIAN_TABLE_YEAR
MAX_HEBREW_YEAR = HEBREW_YEAR_OF_1_AD + LAST_GREGORIAN_TABLE_YEAR
MAX_MONTH_PLUS_ONE = 14
DEFAULT_TWO_DIGIT_YEAR_MAX = 5790

HEBREW_TABLE = (
    7, 3, 17, 3, 0, 4, 11, 2, 21, 6, 1, 3, 13, 2, 25, 4, 5, 3, 16, 2,
    27, 6, 9, 1, 20, 2, 0, 6, 11, 3, 23, 4, 4, 2, 14, 3, 27, 4, 8, 2,
    18, 3, 28, 6, 11, 1, 22, 5, 2, 3, 12, 3, 25, 4, 6, 2, 16, 3, 26, 6,
    8, 2, 20, 1, 0, 6, 11, 2, 24, 4, 4, 3, 15, 2, 25, 6, 8, 1, 19, 2,
    29, 6, 9, 3, 22, 4, 3, 2, 13, 3, 25, 4, 6, 3, 17, 2, 27, 6, 7, 3,
    19, 2, 31, 4, 11, 3, 23, 4, 5, 2, 15, 3, 25, 6, 6, 2, 19, 1, 29, 6,
    10, 2, 22, 4, 3, 3, 14, 2, 24, 6, 6, 1, 17, 3, 28, 5, 8, 3, 20, 1,
    32, 5, 12, 3, 22, 6, 4, 1, 16, 2, 26, 6, 6, 3, 17, 2, 0, 4, 10, 3,
    22, 4, 3, 2, 14, 3, 24, 6, 5, 2, 17, 1, 28, 6, 9, 2, 19, 3, 31, 4,
    13, 2, 23, 6, 3, 3, 15, 1, 27, 5, 7, 3, 17, 3, 29, 4, 11, 2, 21, 6,
    3, 1, 14, 2, 25, 6, 5, 3, 16, 2, 28, 4, 9, 3, 20, 2, 0, 6, 12, 1,
    23, 6, 4, 2, 14, 3, 26, 4, 8, 2, 18, 3, 0, 4, 10, 3, 21, 5, 1, 3,
    13, 1, 24, 5, 5, 3, 15, 3, 27, 4, 8, 2, 19, 3, 29, 6, 10, 2, 22, 4,
    3, 3, 14, 2, 26, 4, 6, 3, 18, 2, 28, 6, 10, 1, 20, 6, 2, 2, 12, 3,
    24, 4, 5, 2, 16, 3, 28, 4, 8, 3, 19, 2, 0, 6, 12, 1, 23, 5, 3, 3,
    14, 3, 26, 4, 7, 2, 17, 3, 28, 6, 9, 2, 21, 4, 1, 3, 13, 2, 25, 4,
    5, 3, 16, 2, 27, 6, 9, 1, 19, 3, 0, 5, 11, 3, 23, 4, 4, 2, 14, 3,
    25, 6, 7, 1, 18, 2, 28, 6, 9, 3, 21, 4, 2, 2, 12, 3, 25, 4, 6, 2,
    16, 3, 26, 6, 8, 2, 20, 1, 0, 6, 11, 2, 22, 6, 4, 1, 15, 2, 25, 6,
    6, 3, 18, 1, 29, 5, 9, 3, 22, 4, 2, 3, 13, 2, 23, 6, 4, 3, 15, 2,
    27, 4, 7, 3, 19, 2, 31, 4, 11, 3, 21, 6, 3, 2, 15, 1, 25, 6, 6, 2,
    17, 3, 29, 4, 10, 2, 20, 6, 3, 1, 13, 3, 24, 5, 4, 3, 16, 1, 27, 5,
    7, 3, 17, 3, 0, 4, 11, 2, 21, 6, 1, 3, 13, 2, 25, 4, 5, 3, 16, 2,
    29, 4, 9, 3, 19, 6, 30, 2, 13, 1, 23, 6, 4, 2, 14, 3, 27, 4, 8, 2,
    18, 3, 0, 4, 11, 3, 22, 5, 2, 3, 14, 1, 26, 5, 6, 3, 16, 3, 28, 4,
    10, 2, 20, 6, 30, 3, 11, 2, 24, 4, 4, 3, 15, 2, 25, 6, 8, 1, 19, 2,
    29, 6, 9, 3, 22, 4, 3, 2, 13, 3, 25, 4, 7, 2, 17, 3, 27, 6, 9, 1,
    21, 5, 1, 3, 11, 3, 23, 4, 5, 2, 15, 3, 25, 6, 6, 2, 19, 1, 29, 6,
    10, 2, 22, 4, 3, 3, 14, 2, 24, 6, 6, 1, 18, 2, 28, 6, 8, 3, 20, 4,
    2, 2, 12, 3, 24, 4, 4, 3, 16, 2, 26, 6, 6, 3, 17, 2, 0, 4, 10, 3,
    22, 4, 3, 2, 14, 3, 24, 6, 5, 2, 17, 1, 28, 6, 9, 2, 21, 4, 1, 3,
    13, 2, 23, 6, 5, 1, 15, 3, 27, 5, 7, 3, 19, 1, 0, 5, 10, 3, 22, 4,
    2, 3, 13, 2, 24, 6, 4, 3, 15, 2, 27, 4, 8, 3, 20, 4, 1, 2, 11, 3,
    22, 6, 3, 2, 15, 1, 25, 6, 7, 2, 17, 3, 29, 4, 10, 2, 21, 6, 1, 3,
    13, 1, 24, 5, 5, 3, 15, 3, 27, 4, 8, 2, 19, 6, 1, 1, 12, 2, 22, 6,
    3, 3, 14, 2, 26, 4, 6, 3, 18, 2, 28, 6, 10, 1, 20, 6, 2, 2, 12, 3,
    24, 4, 5, 2, 16, 3, 28, 4, 9, 2, 19, 6, 30, 3, 12, 1, 23, 5, 3, 3,
    14, 3, 26, 4, 7, 2, 17, 3, 28, 6, 9, 2, 21, 4, 1, 3, 13, 2, 25, 4,
    5, 3, 16, 2, 27, 6, 9, 1, 19, 6, 30, 2, 11, 3, 23, 4, 4, 2, 14, 3,
    27, 4, 7, 3, 18, 2, 28, 6, 11, 1, 22, 5, 2, 3, 12, 3, 25, 4, 6, 2,
    16, 3, 26, 6, 8, 2, 20, 4, 30, 3, 11, 2, 24, 4, 4, 3, 15, 2, 25, 6,
    8, 1, 18, 3, 29, 5, 9, 3, 22, 4, 3, 2, 13, 3, 23, 6, 6, 1, 17, 2,
    27, 6, 7, 3, 20, 4, 1, 2, 11, 3, 23, 4, 5, 2, 15, 3, 25, 6, 6, 2,
    19, 1, 29, 6, 10, 2, 20, 6, 3, 1, 14, 2, 24, 6, 4, 3, 17, 1, 28, 5,
    8, 3, 20, 4, 1, 3, 12, 2, 22, 6, 2, 3, 14, 2, 26, 4, 6, 3, 17, 2,
    0, 4, 10, 3, 20, 6, 1, 2, 14, 1, 24, 6, 5, 2, 15, 3, 28, 4, 9, 2,
    19, 6, 1, 1, 12, 3, 23, 5, 3, 3, 15, 1, 27, 5, 7, 3, 17, 3, 29, 4,
    11, 2, 21, 6, 1, 3, 12, 2, 25, 4, 5, 3, 16, 2, 28, 4, 9, 3, 19, 6,
    30, 2, 12, 1, 23, 6, 4, 2, 14, 3, 26, 4, 8, 2, 18, 3, 0, 4, 10, 3,
    22, 5, 2, 3, 14, 1, 25, 5, 6, 3, 16, 3, 28, 4, 9, 2, 20, 6, 30, 3,
    11, 2, 23, 4, 4, 3, 15, 2, 27, 4, 7, 3, 19, 2, 29, 6, 11, 1, 21, 6,
    3, 2, 13, 3, 25, 4, 6, 2, 17, 3, 27, 6, 9, 1, 20, 5, 30, 3, 10, 3,
    22, 4, 3, 2, 14, 3, 24, 6, 5, 2, 17, 1, 28, 6, 9, 2, 21, 4, 1, 3,
    13, 2, 23, 6, 5, 1, 16, 2, 27, 6, 7, 3, 19, 4, 30, 2, 11, 3, 23, 4,
    3, 3, 14, 2, 25, 6, 5, 3, 16, 2, 28, 4, 9, 3, 21, 4, 2, 2, 12, 3,
    23, 6, 4, 2, 16, 1, 26, 6, 8, 2, 20, 4, 30, 3, 11, 2, 22, 6, 4, 1,
    14, 3, 25, 5, 6, 3, 18, 1, 29, 5, 9, 3, 22, 4, 2, 3, 13, 2, 23, 6,
    4, 3, 15, 2, 27, 4, 7, 3, 20, 4, 1, 2, 11, 3, 21, 6, 3, 2, 15, 1,
    25, 6, 6, 2, 17, 3, 29, 4, 10, 2, 20, 6, 3, 1, 13, 3, 24, 5, 4, 3,
    17, 1, 28, 5, 8, 3, 18, 6, 1, 1, 12, 2, 22, 6, 2, 3, 14, 2, 26, 4,
    6, 3, 17, 2, 28, 6, 10, 1, 20, 6, 1, 2, 12, 3, 24, 4, 5, 2, 15, 3,
    28, 4, 9, 2, 19, 6, 33, 3, 12, 1, 23, 5, 3, 3, 13, 3, 25, 4, 6, 2,
    16, 3, 26, 6, 8, 2, 20, 4, 30, 3, 11, 2, 24, 4, 4, 3, 15, 2, 25, 6,
    8, 1, 18, 6, 33, 2, 9, 3, 22, 4, 3, 2, 13, 3, 25, 4, 6, 3, 17, 2,
    27, 6, 9, 1, 21, 5, 1, 3, 11, 3, 23, 4, 5, 2, 15, 3, 25, 6, 6, 2,
    19, 4, 33, 3, 10, 2, 22, 4, 3, 3, 14, 2, 24, 6, 6, 1,
)

LUNAR_MONTH_LEN = (
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 30, 29, 29, 29, 30, 29, 30, 29, 30, 29, 30, 29, 0,
    0, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29, 0,
    0, 30, 30, 30, 29, 30, 29, 30, 29, 30, 29, 30, 29, 0,
    0, 30, 29, 29, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29,
    0, 30, 29, 30, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29,
    0, 30, 30, 30, 29, 30, 30, 29, 30, 29, 30, 29, 30, 29,
)

MIN_VALUE = _ticks.new(1583, 1, 1)
MAX_VALUE = _ticks.new(2239, 9, 29, 23, 59, 59, 999).replace(microsecond=999999)
MIN_TICKS = _ticks.ticks(MIN_VALUE)
MAX_TICKS = _ticks.ticks(_ticks.new(2239, 9, 29, 23, 59, 59, 999)) + 9999


class _DateBuffer:

    def __init__(self):
        self.year = 0
        self.month = 0
        self.day = 0


class HebrewCalendar(Calendar):

    hebrew_era = 1
    _ID = 8

    @property
    def min_supported_date_time(self):
        return MIN_VALUE

    @property
    def max_supported_date_time(self):
        return MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.LunisolarCalendar

    @staticmethod
    def _check_year(y, era, name):
        HebrewCalendar._check_era(era)
        if y > MAX_HEBREW_YEAR or y < MIN_HEBREW_YEAR:
            raise _errors.out_of_range(name, y, MIN_HEBREW_YEAR, MAX_HEBREW_YEAR)

    def _check_month(self, year, month, era):
        months = self.get_months_in_year(year, era)
        if month < 1 or month > months:
            raise _errors.out_of_range("month", month, 1, months)

    def _check_day(self, year, month, day, era):
        days = self.get_days_in_month(year, month, era)
        if day < 1 or day > days:
            raise _errors.out_of_range("day", day, 1, days)

    @staticmethod
    def _check_era(era):
        if era != Calendar.current_era and era != HebrewCalendar.hebrew_era:
            raise _errors.invalid_era(era)

    @staticmethod
    def _check_ticks(ticks):
        if ticks < MIN_TICKS or ticks > MAX_TICKS:
            raise ArgumentOutOfRangeException("time", ticks, calendar_range(MIN_VALUE, MAX_VALUE))

    @staticmethod
    def _result(result, part):
        if part == DATE_PART_YEAR:
            return result.year
        if part == DATE_PART_MONTH:
            return result.month
        if part == DATE_PART_DAY:
            return result.day
        raise InvalidOperationException(INTERNAL)

    @staticmethod
    def _lunar_month_day(gregorian_year, lunar):
        index = gregorian_year - FIRST_GREGORIAN_TABLE_YEAR
        if index < 0:
            raise _errors.negative("gregorianYear", index)
        if index > TABLE_SIZE:
            raise _errors.greater("gregorianYear", index, TABLE_SIZE)
        index *= 2
        lunar.day = HEBREW_TABLE[index]
        year_type = HEBREW_TABLE[index + 1]
        if lunar.day == 0:
            lunar.month = 5
            lunar.day = 1
        elif lunar.day == 30:
            lunar.month = 3
        elif lunar.day == 31:
            lunar.month = 5
            lunar.day = 2
        elif lunar.day == 32:
            lunar.month = 5
            lunar.day = 3
        elif lunar.day == 33:
            lunar.month = 3
            lunar.day = 29
        else:
            lunar.month = 4
        return year_type

    @staticmethod
    def _date_part(ticks, part):
        HebrewCalendar._check_ticks(ticks)
        time = _ticks.from_ticks(ticks)
        gregorian_year, gregorian_month, gregorian_day = time.year, time.month, time.day
        lunar = _DateBuffer()
        lunar.year = gregorian_year + HEBREW_YEAR_OF_1_AD
        year_type = HebrewCalendar._lunar_month_day(gregorian_year, lunar)
        result = _DateBuffer()
        result.year, result.month, result.day = lunar.year, lunar.month, lunar.day
        absolute = _ticks.date_to_ticks(gregorian_year, gregorian_month, gregorian_day) // _ticks.PER_DAY
        if gregorian_month == 1 and gregorian_day == 1:
            return HebrewCalendar._result(result, part)
        num_days = absolute - _ticks.date_to_ticks(gregorian_year, 1, 1) // _ticks.PER_DAY
        if num_days + lunar.day <= LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + lunar.month]:
            result.day += num_days
            return HebrewCalendar._result(result, part)
        result.month += 1
        result.day = 1
        num_days -= LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + lunar.month] - lunar.day
        if num_days > 1:
            while num_days > LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + result.month]:
                num_days -= LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + result.month]
                result.month += 1
                if result.month > 13 or LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + result.month] == 0:
                    result.year += 1
                    year_type = HEBREW_TABLE[(gregorian_year + 1 - FIRST_GREGORIAN_TABLE_YEAR) * 2 + 1]
                    result.month = 1
            result.day += num_days - 1
        return HebrewCalendar._result(result, part)

    def add_months(self, time, months):
        try:
            ticks = _ticks.ticks(time)
            y = self._date_part(ticks, DATE_PART_YEAR)
            m = self._date_part(ticks, DATE_PART_MONTH)
            d = self._date_part(ticks, DATE_PART_DAY)
            if months >= 0:
                i = m + months
                while True:
                    months_in_year = self.get_months_in_year(y, self.current_era)
                    if i <= months_in_year:
                        break
                    y += 1
                    i -= months_in_year
            else:
                i = m + months
                if i <= 0:
                    months = -months
                    months -= m
                    y -= 1
                    while True:
                        months_in_year = self.get_months_in_year(y, self.current_era)
                        if months <= months_in_year:
                            break
                        y -= 1
                        months -= months_in_year
                    months_in_year = self.get_months_in_year(y, self.current_era)
                    i = months_in_year - months
            days = self.get_days_in_month(y, i)
            if d > days:
                d = days
            return _ticks.from_ticks(_ticks.ticks(self.to_date_time(y, i, d, 0, 0, 0, 0)) + ticks % _ticks.PER_DAY)
        except ArgumentException:
            raise ArgumentOutOfRangeException("months", months, _errors.ADD_VALUE) from None

    def add_years(self, time, years):
        ticks = _ticks.ticks(time)
        y = self._date_part(ticks, DATE_PART_YEAR)
        m = self._date_part(ticks, DATE_PART_MONTH)
        d = self._date_part(ticks, DATE_PART_DAY)
        y += years
        self._check_year(y, self.current_era, "years")
        months = self.get_months_in_year(y, self.current_era)
        if m > months:
            m = months
        days = self.get_days_in_month(y, m)
        if d > days:
            d = days
        result = _ticks.ticks(self.to_date_time(y, m, d, 0, 0, 0, 0)) + ticks % _ticks.PER_DAY
        self._check_add_result(result, self.min_supported_date_time, self.max_supported_date_time)
        return _ticks.from_ticks(result)

    def get_day_of_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_DAY)

    def get_day_of_week(self, time):
        return DayOfWeek(_ticks.day_of_week(time))

    @staticmethod
    def _year_type(year, era):
        HebrewCalendar._check_year(year, era, "year")
        return HEBREW_TABLE[(year - HEBREW_YEAR_OF_1_AD - FIRST_GREGORIAN_TABLE_YEAR) * 2 + 1]

    def get_day_of_year(self, time):
        year = self.get_year(time)
        if year == 5343:
            begin = _ticks.new(1582, 9, 27)
        else:
            begin = self.to_date_time(year, 1, 1, 0, 0, 0, 0, self.current_era)
        return (_ticks.ticks(time) - _ticks.ticks(begin)) // _ticks.PER_DAY + 1

    def get_days_in_month(self, year, month, era=0):
        self._check_era(era)
        year_type = self._year_type(year, era)
        self._check_month(year, month, era)
        days = LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + month]
        if days == 0:
            raise month_error(month)
        return days

    def get_days_in_year(self, year, era=0):
        self._check_era(era)
        year_type = self._year_type(year, era)
        if year_type < 4:
            return 352 + year_type
        return 382 + (year_type - 3)

    def get_era(self, time):
        return self.hebrew_era

    @property
    def eras(self):
        return [self.hebrew_era]

    def get_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_MONTH)

    def get_months_in_year(self, year, era=0):
        return 13 if self.is_leap_year(year, era) else 12

    def get_year(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_YEAR)

    def is_leap_day(self, year, month, day, era=0):
        if self.is_leap_month(year, month, era):
            self._check_day(year, month, day, era)
            return True
        if self.is_leap_year(year, self.current_era) and month == 6 and day == 30:
            return True
        self._check_day(year, month, day, era)
        return False

    def get_leap_month(self, year, era=0):
        return 7 if self.is_leap_year(year, era) else 0

    def is_leap_month(self, year, month, era=0):
        leap = self.is_leap_year(year, era)
        self._check_month(year, month, era)
        return leap and month == 7

    def is_leap_year(self, year, era=0):
        self._check_year(year, era, "year")
        return (7 * year + 1) % 19 < 7

    @staticmethod
    def _day_difference(year_type, month1, day1, month2, day2):
        if month1 == month2:
            return day1 - day2
        swap = month1 > month2
        if swap:
            month1, day1, month2, day2 = month2, day2, month1, day1
        days = LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + month1] - day1
        month1 += 1
        while month1 < month2:
            days += LUNAR_MONTH_LEN[year_type * MAX_MONTH_PLUS_ONE + month1]
            month1 += 1
        days += day2
        return days if swap else -days

    @staticmethod
    def _hebrew_to_gregorian(year, month, day, hour, minute, second, millisecond):
        gregorian_year = year - HEBREW_YEAR_OF_1_AD
        jan_1 = _DateBuffer()
        year_type = HebrewCalendar._lunar_month_day(gregorian_year, jan_1)
        if month == jan_1.month and day == jan_1.day:
            return _ticks.ticks(_ticks.new(gregorian_year, 1, 1, hour, minute, second, millisecond))
        days = HebrewCalendar._day_difference(year_type, month, day, jan_1.month, jan_1.day)
        new_year = _ticks.date_to_ticks(gregorian_year, 1, 1)
        return new_year + days * _ticks.PER_DAY + _ticks.time_to_ticks(hour, minute, second, millisecond)

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        self._check_year(year, era, "year")
        self._check_month(year, month, era)
        self._check_day(year, month, day, era)
        ticks = self._hebrew_to_gregorian(year, month, day, hour, minute, second, millisecond)
        self._check_ticks(ticks)
        return _ticks.from_ticks(ticks)

    @property
    def two_digit_year_max(self):
        if self._two_digit_year_max == -1:
            self._two_digit_year_max = DEFAULT_TWO_DIGIT_YEAR_MAX
        return self._two_digit_year_max

    @two_digit_year_max.setter
    def two_digit_year_max(self, value):
        self._verify_writable()
        if value != 99:
            self._check_year(value, self.hebrew_era, "value")
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        if year < 100:
            return super().to_four_digit_year(year)
        if year > MAX_HEBREW_YEAR or year < MIN_HEBREW_YEAR:
            raise _errors.out_of_range("year", year, MIN_HEBREW_YEAR, MAX_HEBREW_YEAR)
        return year
