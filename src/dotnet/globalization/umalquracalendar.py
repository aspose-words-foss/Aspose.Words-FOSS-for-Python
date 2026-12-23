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

MIN_CALENDAR_YEAR = 1318
MAX_CALENDAR_YEAR = 1500
DATE_PART_YEAR = 0
DATE_PART_DAY_OF_YEAR = 1
DATE_PART_MONTH = 2
DATE_PART_DAY = 3
DEFAULT_TWO_DIGIT_YEAR_MAX = 1451

YEAR_INFO = (
    (0x02EA, 1900, 4, 30),
    (0x06E9, 1901, 4, 19),
    (0x0ED2, 1902, 4, 9),
    (0x0EA4, 1903, 3, 30),
    (0x0D4A, 1904, 3, 18),
    (0x0A96, 1905, 3, 7),
    (0x0536, 1906, 2, 24),
    (0x0AB5, 1907, 2, 13),
    (0x0DAA, 1908, 2, 3),
    (0x0BA4, 1909, 1, 23),
    (0x0B49, 1910, 1, 12),
    (0x0A93, 1911, 1, 1),
    (0x052B, 1911, 12, 21),
    (0x0A57, 1912, 12, 9),
    (0x04B6, 1913, 11, 29),
    (0x0AB5, 1914, 11, 18),
    (0x05AA, 1915, 11, 8),
    (0x0D55, 1916, 10, 27),
    (0x0D2A, 1917, 10, 17),
    (0x0A56, 1918, 10, 6),
    (0x04AE, 1919, 9, 25),
    (0x095D, 1920, 9, 13),
    (0x02EC, 1921, 9, 3),
    (0x06D5, 1922, 8, 23),
    (0x06AA, 1923, 8, 13),
    (0x0555, 1924, 8, 1),
    (0x04AB, 1925, 7, 21),
    (0x095B, 1926, 7, 10),
    (0x02BA, 1927, 6, 30),
    (0x0575, 1928, 6, 18),
    (0x0BB2, 1929, 6, 8),
    (0x0764, 1930, 5, 29),
    (0x0749, 1931, 5, 18),
    (0x0655, 1932, 5, 6),
    (0x02AB, 1933, 4, 25),
    (0x055B, 1934, 4, 14),
    (0x0ADA, 1935, 4, 4),
    (0x06D4, 1936, 3, 24),
    (0x0EC9, 1937, 3, 13),
    (0x0D92, 1938, 3, 3),
    (0x0D25, 1939, 2, 20),
    (0x0A4D, 1940, 2, 9),
    (0x02AD, 1941, 1, 28),
    (0x056D, 1942, 1, 17),
    (0x0B6A, 1943, 1, 7),
    (0x0B52, 1943, 12, 28),
    (0x0AA5, 1944, 12, 16),
    (0x0A4B, 1945, 12, 5),
    (0x0497, 1946, 11, 24),
    (0x0937, 1947, 11, 13),
    (0x02B6, 1948, 11, 2),
    (0x0575, 1949, 10, 22),
    (0x0D6A, 1950, 10, 12),
    (0x0D52, 1951, 10, 2),
    (0x0A96, 1952, 9, 20),
    (0x092D, 1953, 9, 9),
    (0x025D, 1954, 8, 29),
    (0x04DD, 1955, 8, 18),
    (0x0ADA, 1956, 8, 7),
    (0x05D4, 1957, 7, 28),
    (0x0DA9, 1958, 7, 17),
    (0x0D52, 1959, 7, 7),
    (0x0AAA, 1960, 6, 25),
    (0x04D6, 1961, 6, 14),
    (0x09B6, 1962, 6, 3),
    (0x0374, 1963, 5, 24),
    (0x0769, 1964, 5, 12),
    (0x0752, 1965, 5, 2),
    (0x06A5, 1966, 4, 21),
    (0x054B, 1967, 4, 10),
    (0x0AAB, 1968, 3, 29),
    (0x055A, 1969, 3, 19),
    (0x0AD5, 1970, 3, 8),
    (0x0DD2, 1971, 2, 26),
    (0x0DA4, 1972, 2, 16),
    (0x0D49, 1973, 2, 4),
    (0x0A95, 1974, 1, 24),
    (0x052D, 1975, 1, 13),
    (0x0A5D, 1976, 1, 2),
    (0x055A, 1976, 12, 22),
    (0x0AD5, 1977, 12, 11),
    (0x06AA, 1978, 12, 1),
    (0x0695, 1979, 11, 20),
    (0x052B, 1980, 11, 8),
    (0x0A57, 1981, 10, 28),
    (0x04AE, 1982, 10, 18),
    (0x0976, 1983, 10, 7),
    (0x056C, 1984, 9, 26),
    (0x0B55, 1985, 9, 15),
    (0x0AAA, 1986, 9, 5),
    (0x0A55, 1987, 8, 25),
    (0x04AD, 1988, 8, 13),
    (0x095D, 1989, 8, 2),
    (0x02DA, 1990, 7, 23),
    (0x05D9, 1991, 7, 12),
    (0x0DB2, 1992, 7, 1),
    (0x0BA4, 1993, 6, 21),
    (0x0B4A, 1994, 6, 10),
    (0x0A55, 1995, 5, 30),
    (0x02B5, 1996, 5, 18),
    (0x0575, 1997, 5, 7),
    (0x0B6A, 1998, 4, 27),
    (0x0BD2, 1999, 4, 17),
    (0x0BC4, 2000, 4, 6),
    (0x0B89, 2001, 3, 26),
    (0x0A95, 2002, 3, 15),
    (0x052D, 2003, 3, 4),
    (0x05AD, 2004, 2, 21),
    (0x0B6A, 2005, 2, 10),
    (0x06D4, 2006, 1, 31),
    (0x0DC9, 2007, 1, 20),
    (0x0D92, 2008, 1, 10),
    (0x0AA6, 2008, 12, 29),
    (0x0956, 2009, 12, 18),
    (0x02AE, 2010, 12, 7),
    (0x056D, 2011, 11, 26),
    (0x036A, 2012, 11, 15),
    (0x0B55, 2013, 11, 4),
    (0x0AAA, 2014, 10, 25),
    (0x094D, 2015, 10, 14),
    (0x049D, 2016, 10, 2),
    (0x095D, 2017, 9, 21),
    (0x02BA, 2018, 9, 11),
    (0x05B5, 2019, 8, 31),
    (0x05AA, 2020, 8, 20),
    (0x0D55, 2021, 8, 9),
    (0x0A9A, 2022, 7, 30),
    (0x092E, 2023, 7, 19),
    (0x026E, 2024, 7, 7),
    (0x055D, 2025, 6, 26),
    (0x0ADA, 2026, 6, 16),
    (0x06D4, 2027, 6, 6),
    (0x06A5, 2028, 5, 25),
    (0x054B, 2029, 5, 14),
    (0x0A97, 2030, 5, 3),
    (0x054E, 2031, 4, 23),
    (0x0AAE, 2032, 4, 11),
    (0x05AC, 2033, 4, 1),
    (0x0BA9, 2034, 3, 21),
    (0x0D92, 2035, 3, 11),
    (0x0B25, 2036, 2, 28),
    (0x064B, 2037, 2, 16),
    (0x0CAB, 2038, 2, 5),
    (0x055A, 2039, 1, 26),
    (0x0B55, 2040, 1, 15),
    (0x06D2, 2041, 1, 4),
    (0x0EA5, 2041, 12, 24),
    (0x0E4A, 2042, 12, 14),
    (0x0A95, 2043, 12, 3),
    (0x052D, 2044, 11, 21),
    (0x0AAD, 2045, 11, 10),
    (0x036C, 2046, 10, 31),
    (0x0759, 2047, 10, 20),
    (0x06D2, 2048, 10, 9),
    (0x0695, 2049, 9, 28),
    (0x052D, 2050, 9, 17),
    (0x0A5B, 2051, 9, 6),
    (0x04BA, 2052, 8, 26),
    (0x09BA, 2053, 8, 15),
    (0x03B4, 2054, 8, 5),
    (0x0B69, 2055, 7, 25),
    (0x0B52, 2056, 7, 14),
    (0x0AA6, 2057, 7, 3),
    (0x04B6, 2058, 6, 22),
    (0x096D, 2059, 6, 11),
    (0x02EC, 2060, 5, 31),
    (0x06D9, 2061, 5, 20),
    (0x0EB2, 2062, 5, 10),
    (0x0D54, 2063, 4, 30),
    (0x0D2A, 2064, 4, 18),
    (0x0A56, 2065, 4, 7),
    (0x04AE, 2066, 3, 27),
    (0x096D, 2067, 3, 16),
    (0x0D6A, 2068, 3, 5),
    (0x0B54, 2069, 2, 23),
    (0x0B29, 2070, 2, 12),
    (0x0A93, 2071, 2, 1),
    (0x052B, 2072, 1, 21),
    (0x0A57, 2073, 1, 9),
    (0x0536, 2073, 12, 30),
    (0x0AB5, 2074, 12, 19),
    (0x06AA, 2075, 12, 9),
    (0x0E93, 2076, 11, 27),
    (0x0000, 2077, 11, 17),
)

FLAGS = tuple(row[0] for row in YEAR_INFO)
STARTS = tuple(_ticks.date_to_ticks(row[1], row[2], row[3]) for row in YEAR_INFO)
MIN_VALUE = _ticks.new(1900, 4, 30)
MAX_VALUE = _ticks.new(2077, 11, 16, 23, 59, 59, 999).replace(microsecond=999999)
MIN_TICKS = _ticks.ticks(MIN_VALUE)
MAX_TICKS = _ticks.ticks(_ticks.new(2077, 11, 16, 23, 59, 59, 999)) + 9999


def _absolute_date(year, month, day):
    days = day - 1
    index = year - MIN_CALENDAR_YEAR
    flags = FLAGS[index]
    for _ in range(1, month):
        days = days + 29 + (flags & 1)
        flags >>= 1
    return STARTS[index] // _ticks.PER_DAY + days


def _gregorian_to_hijri(ticks):
    index = (ticks - MIN_TICKS) // _ticks.PER_DAY // 355
    while True:
        index += 1
        if not ticks > STARTS[index]:
            break
    if ticks != STARTS[index]:
        index -= 1
    days = (ticks - STARTS[index]) / _ticks.PER_DAY
    year = index + MIN_CALENDAR_YEAR
    month = 1
    day = 1
    flags = FLAGS[index]
    per_month = 29 + (flags & 1)
    while days >= per_month:
        days -= per_month
        flags >>= 1
        per_month = 29 + (flags & 1)
        month += 1
    day += int(days)
    return year, month, day


class UmAlQuraCalendar(Calendar):

    um_al_qura_era = 1
    _ID = 23

    @property
    def min_supported_date_time(self):
        return MIN_VALUE

    @property
    def max_supported_date_time(self):
        return MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.LunarCalendar

    def _base_id(self):
        return 6

    @property
    def _days_in_year_before_min_supported_year(self):
        return 355

    @staticmethod
    def _check_ticks(ticks):
        if ticks < MIN_TICKS or ticks > MAX_TICKS:
            raise ArgumentOutOfRangeException("time", ticks, calendar_range(MIN_VALUE, MAX_VALUE))

    @staticmethod
    def _check_era(era):
        if era != Calendar.current_era and era != UmAlQuraCalendar.um_al_qura_era:
            raise _errors.invalid_era(era)

    @staticmethod
    def _check_year(year, era):
        UmAlQuraCalendar._check_era(era)
        if year < MIN_CALENDAR_YEAR or year > MAX_CALENDAR_YEAR:
            raise _errors.out_of_range("year", year, MIN_CALENDAR_YEAR, MAX_CALENDAR_YEAR)

    @staticmethod
    def _check_year_month(year, month, era):
        UmAlQuraCalendar._check_year(year, era)
        if month < 1 or month > 12:
            raise month_error(month)

    @staticmethod
    def _date_part(ticks, part):
        UmAlQuraCalendar._check_ticks(ticks)
        year, month, day = _gregorian_to_hijri(ticks)
        if part == DATE_PART_YEAR:
            return year
        if part == DATE_PART_MONTH:
            return month
        if part == DATE_PART_DAY:
            return day
        if part == DATE_PART_DAY_OF_YEAR:
            return _absolute_date(year, month, day) - _absolute_date(year, 1, 1) + 1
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
        if d > 29:
            days = self.get_days_in_month(y, m)
            if d > days:
                d = days
        self._check_year(y, self.um_al_qura_era)
        result = date_time(_absolute_date(y, m, d) * _ticks.PER_DAY + ticks % _ticks.PER_DAY)
        self._check_add_result(_ticks.ticks(result), self.min_supported_date_time, self.max_supported_date_time)
        return result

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
        return 29 if FLAGS[year - MIN_CALENDAR_YEAR] & (1 << month - 1) == 0 else 30

    @staticmethod
    def _real_days_in_year(year):
        days = 0
        flags = FLAGS[year - MIN_CALENDAR_YEAR]
        for _ in range(12):
            days = days + 29 + (flags & 1)
            flags >>= 1
        return days

    def get_days_in_year(self, year, era=0):
        self._check_year(year, era)
        return self._real_days_in_year(year)

    def get_era(self, time):
        self._check_ticks(_ticks.ticks(time))
        return self.um_al_qura_era

    @property
    def eras(self):
        return [self.um_al_qura_era]

    def get_month(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_MONTH)

    def get_months_in_year(self, year, era=0):
        self._check_year(year, era)
        return 12

    def get_year(self, time):
        return self._date_part(_ticks.ticks(time), DATE_PART_YEAR)

    def is_leap_day(self, year, month, day, era=0):
        if 1 <= day <= 29:
            self._check_year_month(year, month, era)
            return False
        days = self.get_days_in_month(year, month, era)
        if day < 1 or day > days:
            raise ArgumentOutOfRangeException("day", day, DAY.format(days, month))
        return False

    def get_leap_month(self, year, era=0):
        self._check_year(year, era)
        return 0

    def is_leap_month(self, year, month, era=0):
        self._check_year_month(year, month, era)
        return False

    def is_leap_year(self, year, era=0):
        self._check_year(year, era)
        return self._real_days_in_year(year) == 355

    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        if 1 <= day <= 29:
            self._check_year_month(year, month, era)
        else:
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
        if value != 99 and (value < MIN_CALENDAR_YEAR or value > MAX_CALENDAR_YEAR):
            raise _errors.out_of_range("value", value, MIN_CALENDAR_YEAR, MAX_CALENDAR_YEAR)
        self._verify_writable()
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        if year < 100:
            return super().to_four_digit_year(year)
        if year < MIN_CALENDAR_YEAR or year > MAX_CALENDAR_YEAR:
            raise _errors.out_of_range("year", year, MIN_CALENDAR_YEAR, MAX_CALENDAR_YEAR)
        return year
