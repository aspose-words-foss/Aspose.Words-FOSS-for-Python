from __future__ import annotations
import copy
from abc import ABC, abstractmethod

from dotnet.exceptions import ArgumentException

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import _dates
    from dotnet.globalization import _errors
    from dotnet.globalization import _ticks
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
    from dotnet.globalization.calendarweekrule import CalendarWeekRule
    from dotnet.globalization.dayofweek import DayOfWeek
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _dates = _lazy_import(globals(), '_dates', 'dotnet.globalization', '_dates')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    _ticks = _lazy_import(globals(), '_ticks', 'dotnet.globalization', '_ticks')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')
    CalendarWeekRule = _lazy_import(globals(), 'CalendarWeekRule', 'dotnet.globalization.calendarweekrule', 'CalendarWeekRule')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization.dayofweek', 'DayOfWeek')


class Calendar(ABC):

    current_era = 0
    _ID = 0

    def __init__(self):
        self._is_read_only = False
        self._two_digit_year_max = -1

    @property
    def min_supported_date_time(self):
        return _ticks.MIN_VALUE

    @property
    def max_supported_date_time(self):
        return _ticks.MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.Unknown

    def _id(self):
        return self._ID

    def _base_id(self):
        return self._id()

    @property
    def is_read_only(self):
        return self._is_read_only

    def clone(self):
        o = copy.copy(self)
        o._is_read_only = False
        return o

    @staticmethod
    def read_only(calendar):
        if calendar is None:
            raise ArgumentNullException("calendar")
        if calendar.is_read_only:
            return calendar
        o = copy.copy(calendar)
        o._is_read_only = True
        return o

    def _verify_writable(self):
        if self._is_read_only:
            raise _errors.read_only()

    def _current_era_value(self):
        return 1

    @staticmethod
    def _check_add_result(ticks, min_value, max_value):
        if ticks < _ticks.ticks(min_value) or ticks > _ticks.ticks(max_value):
            raise ArgumentException(_errors.RESULT_RANGE.format(_dates.general(min_value), _dates.general(max_value)))

    def _add(self, time, value, scale):
        temp = value * scale + (0.5 if value >= 0 else -0.5)
        if not (-_ticks.MAX_MILLIS < temp < _ticks.MAX_MILLIS):
            raise ArgumentOutOfRangeException("value", value, _errors.ADD_VALUE)
        ticks = _ticks.ticks(time) + int(temp) * _ticks.PER_MILLISECOND
        self._check_add_result(ticks, self.min_supported_date_time, self.max_supported_date_time)
        return _ticks.from_ticks(ticks)

    def add_milliseconds(self, time, milliseconds):
        return self._add(time, milliseconds, 1)

    def add_days(self, time, days):
        return self._add(time, days, _ticks.MILLISECONDS_PER_DAY)

    def add_hours(self, time, hours):
        return self._add(time, hours, 3_600_000)

    def add_minutes(self, time, minutes):
        return self._add(time, minutes, 60_000)

    @abstractmethod
    def add_months(self, time, months):
        raise NotImplementedError

    def add_seconds(self, time, seconds):
        return self._add(time, seconds, 1000)

    def add_weeks(self, time, weeks):
        return self.add_days(time, weeks * 7)

    @abstractmethod
    def add_years(self, time, years):
        raise NotImplementedError

    @abstractmethod
    def get_day_of_month(self, time):
        raise NotImplementedError

    @abstractmethod
    def get_day_of_week(self, time):
        raise NotImplementedError

    @abstractmethod
    def get_day_of_year(self, time):
        raise NotImplementedError

    @abstractmethod
    def get_days_in_month(self, year, month, era=0):
        raise NotImplementedError

    @abstractmethod
    def get_days_in_year(self, year, era=0):
        raise NotImplementedError

    @abstractmethod
    def get_era(self, time):
        raise NotImplementedError

    @property
    @abstractmethod
    def eras(self):
        raise NotImplementedError

    def get_hour(self, time):
        return time.hour

    def get_milliseconds(self, time):
        return float(time.microsecond // 1000)

    def get_minute(self, time):
        return time.minute

    @abstractmethod
    def get_month(self, time):
        raise NotImplementedError

    @abstractmethod
    def get_months_in_year(self, year, era=0):
        raise NotImplementedError

    def get_second(self, time):
        return time.second

    def _first_day_week_of_year(self, time, first_day_of_week):
        day_of_year = self.get_day_of_year(time) - 1
        day_for_jan_1 = int(self.get_day_of_week(time)) - day_of_year % 7
        offset = (day_for_jan_1 - first_day_of_week + 14) % 7
        return (day_of_year + offset) // 7 + 1

    def _week_of_year_full_days(self, time, first_day_of_week, full_days):
        day_of_year = self.get_day_of_year(time) - 1
        day_for_jan_1 = int(self.get_day_of_week(time)) - day_of_year % 7
        offset = (first_day_of_week - day_for_jan_1 + 14) % 7
        if offset != 0 and offset >= full_days:
            offset -= 7
        day = day_of_year - offset
        if day >= 0:
            return day // 7 + 1
        if _ticks.ticks(time) <= _ticks.ticks(self.min_supported_date_time) + day_of_year * _ticks.PER_DAY:
            return self._week_of_year_of_min_supported(first_day_of_week, full_days)
        earlier = _ticks.from_ticks(_ticks.ticks(time) - (day_of_year + 1) * _ticks.PER_DAY)
        return self._week_of_year_full_days(earlier, first_day_of_week, full_days)

    def _week_of_year_of_min_supported(self, first_day_of_week, minimum_days):
        day_of_year = self.get_day_of_year(self.min_supported_date_time) - 1
        first = int(self.get_day_of_week(self.min_supported_date_time)) - day_of_year % 7
        offset = (first_day_of_week + 7 - first) % 7
        if offset == 0 or offset >= minimum_days:
            return 1
        before = self._days_in_year_before_min_supported_year - 1
        previous = first - 1 - before % 7
        partial = (first_day_of_week - previous + 14) % 7
        day = before - partial
        if partial >= minimum_days:
            day += 7
        return day // 7 + 1

    @property
    def _days_in_year_before_min_supported_year(self):
        return 365

    def get_week_of_year(self, time, rule, first_day_of_week):
        if first_day_of_week < DayOfWeek.Sunday or first_day_of_week > DayOfWeek.Saturday:
            raise _errors.out_of_range("firstDayOfWeek", DayOfWeek(first_day_of_week), DayOfWeek.Sunday, DayOfWeek.Saturday)
        if rule == CalendarWeekRule.FirstDay:
            return self._first_day_week_of_year(time, int(first_day_of_week))
        if rule == CalendarWeekRule.FirstFullWeek:
            return self._week_of_year_full_days(time, int(first_day_of_week), 7)
        if rule == CalendarWeekRule.FirstFourDayWeek:
            return self._week_of_year_full_days(time, int(first_day_of_week), 4)
        raise _errors.out_of_range("rule", CalendarWeekRule(rule), CalendarWeekRule.FirstDay, CalendarWeekRule.FirstFourDayWeek)

    @abstractmethod
    def get_year(self, time):
        raise NotImplementedError

    @abstractmethod
    def is_leap_day(self, year, month, day, era=0):
        raise NotImplementedError

    @abstractmethod
    def is_leap_month(self, year, month, era=0):
        raise NotImplementedError

    def get_leap_month(self, year, era=0):
        if not self.is_leap_year(year, era):
            return 0
        for month in range(1, self.get_months_in_year(year, era) + 1):
            if self.is_leap_month(year, month, era):
                return month
        return 0

    @abstractmethod
    def is_leap_year(self, year, era=0):
        raise NotImplementedError

    @abstractmethod
    def to_date_time(self, year, month, day, hour, minute, second, millisecond, era=0):
        raise NotImplementedError

    def _try_to_date_time(self, year, month, day, hour, minute, second, millisecond, era):
        try:
            return self.to_date_time(year, month, day, hour, minute, second, millisecond, era)
        except ArgumentException:
            return None

    def _is_valid_year(self, year, era):
        return self.get_year(self.min_supported_date_time) <= year <= self.get_year(self.max_supported_date_time)

    def _is_valid_month(self, year, month, era):
        return self._is_valid_year(year, era) and 1 <= month <= self.get_months_in_year(year, era)

    def _is_valid_day(self, year, month, day, era):
        return self._is_valid_month(year, month, era) and 1 <= day <= self.get_days_in_month(year, month, era)

    @property
    def two_digit_year_max(self):
        return self._two_digit_year_max

    @two_digit_year_max.setter
    def two_digit_year_max(self, value):
        self._verify_writable()
        self._two_digit_year_max = value

    def to_four_digit_year(self, year):
        if year < 0:
            raise _errors.negative("year", year)
        if year < 100:
            return (self.two_digit_year_max // 100 - (1 if year > self.two_digit_year_max % 100 else 0)) * 100 + year
        return year

    @staticmethod
    def _time_to_ticks(hour, minute, second, millisecond):
        return _ticks.time_to_ticks(hour, minute, second, millisecond)
