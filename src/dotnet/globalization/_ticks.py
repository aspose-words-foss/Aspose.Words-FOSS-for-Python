from __future__ import annotations
from datetime import datetime, timedelta


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import _errors
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')

PER_MILLISECOND = 10_000
PER_SECOND = 10_000_000
PER_MINUTE = 600_000_000
PER_HOUR = 36_000_000_000
PER_DAY = 864_000_000_000
MILLISECONDS_PER_DAY = 86_400_000
DAYS_TO_10000 = 3_652_059
MAX_MILLIS = DAYS_TO_10000 * MILLISECONDS_PER_DAY
MIN_TICKS = 0
MAX_TICKS = DAYS_TO_10000 * PER_DAY - 1
MIN_VALUE = datetime(1, 1, 1)
MAX_VALUE = datetime.max
DAYS_TO_MONTH_365 = (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365)
DAYS_TO_MONTH_366 = (0, 31, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335, 366)


def ticks(time):
    delta = time.replace(tzinfo=None) - MIN_VALUE
    return delta.days * PER_DAY + delta.seconds * PER_SECOND + delta.microseconds * 10


def from_ticks(value):
    return MIN_VALUE + timedelta(microseconds=value // 10)


def leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def is_leap_year(year):
    if year < 1 or year > 9999:
        raise ArgumentOutOfRangeException("year", _errors.YEAR)
    return leap(year)


def days_in_month(year, month):
    if month < 1 or month > 12:
        raise ArgumentOutOfRangeException("month", month, _errors.MONTH)
    days = DAYS_TO_MONTH_366 if is_leap_year(year) else DAYS_TO_MONTH_365
    return days[month] - days[month - 1]


def day_of_week(time):
    return (time.weekday() + 1) % 7


def day_of_year(time):
    return time.timetuple().tm_yday


def time_to_ticks(hour, minute, second, millisecond):
    if not (0 <= hour < 24 and 0 <= minute < 60 and 0 <= second < 60):
        raise ArgumentOutOfRangeException(None, _errors.BAD_TIME)
    if not 0 <= millisecond < 1000:
        raise _errors.out_of_range("millisecond", millisecond, 0, 999)
    return (hour * 3600 + minute * 60 + second) * PER_SECOND + millisecond * PER_MILLISECOND


def date_to_ticks(year, month, day):
    if 1 <= year <= 9999 and 1 <= month <= 12:
        days = DAYS_TO_MONTH_366 if leap(year) else DAYS_TO_MONTH_365
        if 1 <= day <= days[month] - days[month - 1]:
            y = year - 1
            return (y * 365 + y // 4 - y // 100 + y // 400 + days[month - 1] + day - 1) * PER_DAY
    raise ArgumentOutOfRangeException(None, _errors.BAD_DATE)


def new(year, month, day, hour=0, minute=0, second=0, millisecond=0):
    ticks = date_to_ticks(year, month, day)
    if not (0 <= hour < 24 and 0 <= minute < 60 and 0 <= second < 60):
        raise ArgumentOutOfRangeException(None, _errors.BAD_TIME)
    if not 0 <= millisecond < 1000:
        raise ArgumentOutOfRangeException("millisecond", _errors.RANGE.format(0, 999))
    return from_ticks(ticks + (hour * 3600 + minute * 60 + second) * PER_SECOND + millisecond * PER_MILLISECOND)

