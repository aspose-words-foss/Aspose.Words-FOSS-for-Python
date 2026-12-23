from __future__ import annotations
from enum import Enum

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

READ_ONLY = "Instance is read-only."
RANGE = "Valid values are between {0} and {1}, inclusive."
INVALID_ERA = "Era value was not valid."
BAD_DATE = "Year, Month, and Day parameters describe an un-representable DateTime."
BAD_TIME = "Hour, Minute, and Second parameters describe an un-representable DateTime."
ADD_VALUE = "Value to add was out of range."
RESULT_RANGE = ("The result is out of the supported range for this calendar. The result should be between {0} "
                "(Gregorian date) and {1} (Gregorian date), inclusive.")
CALENDAR_RANGE = ("Specified time is not supported in this calendar. It should be between {0} (Gregorian date) and {1} "
                  "(Gregorian date), inclusive.")
YEAR = "Year must be between 1 and 9999."
MONTH = "Month must be between one and twelve."
EMPTY = "The value cannot be an empty string."


def shown(value):
    return value.name if isinstance(value, Enum) else value


def read_only():
    return InvalidOperationException(READ_ONLY)


def null(param):
    return ArgumentNullException(param)


def out_of_range(param, value, low, high):
    return ArgumentOutOfRangeException(param, shown(value), RANGE.format(shown(low), shown(high)))


def negative(param, value):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be a non-negative value.")


def greater(param, value, other):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be less than or equal to '{other}'.")


def invalid_era(era):
    return ArgumentOutOfRangeException("era", era, INVALID_ERA)


def not_null_or_empty(value, param="value"):
    if value is None:
        raise ArgumentNullException(param)
    if value == "":
        raise ArgumentException(EMPTY, param)
