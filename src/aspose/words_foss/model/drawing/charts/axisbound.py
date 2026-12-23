from __future__ import annotations

import datetime
import struct
from typing import overload

from dotnet.exceptions import ArgumentException
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatting
    from dotnet.globalization import NumberFormatting
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

_MILLIS_PER_DAY = 86400000
_DAYS_TO_1899 = 693593
_DAYS_TO_10000 = 3652059
_MAX_MILLIS = _DAYS_TO_10000 * _MILLIS_PER_DAY
_OLE_MIN = -657435.0
_OLE_MAX = 2958466.0
_OLE_EPOCH = datetime.datetime(1899, 12, 30)
_OLE_INVALID_MESSAGE = "Not a valid OLE Automation Date."


def _wrap32(value: int) -> int:
    value &= 0xFFFFFFFF
    return value - 0x100000000 if value & 0x80000000 else value


def _double_hash_code(value: float) -> int:
    bits = struct.unpack("<Q", struct.pack("<d", value))[0]
    if value != value or value == 0.0:
        bits &= 0x7FF0000000000000
    return _wrap32((bits & 0xFFFFFFFF) ^ (bits >> 32))


def _to_oa_date(value: datetime.datetime) -> float:
    delta = value - _OLE_EPOCH
    micros = (delta.days * 86400 + delta.seconds) * 1000000 + delta.microseconds
    millis = abs(micros) // 1000
    if micros < 0:
        millis = -millis
    return millis / _MILLIS_PER_DAY


def _from_oa_date(value: float) -> datetime.datetime:
    if not (value < _OLE_MAX and value > _OLE_MIN):
        raise ArgumentException(_OLE_INVALID_MESSAGE)
    millis = int(value * _MILLIS_PER_DAY + (0.5 if value >= 0 else -0.5))
    if millis < 0:
        remainder = -((-millis) % _MILLIS_PER_DAY)
        millis -= remainder * 2
    millis += _DAYS_TO_1899 * _MILLIS_PER_DAY
    if millis < 0 or millis >= _MAX_MILLIS:
        raise ArgumentException(_OLE_INVALID_MESSAGE)
    return datetime.datetime(1, 1, 1) + datetime.timedelta(milliseconds=millis)


class AxisBound:
    __min_exclusive_date: datetime.datetime = datetime.datetime(100, 1, 1)
    __max_date: datetime.datetime = datetime.datetime.max
    __min_exclusive_date_value: float = -657435.0
    __max_exclusive_date_value: float = 2958466.0
    Auto: AxisBound

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self, datetime: datetime.datetime, /) -> None: ...
    def __init__(self, value: float | datetime.datetime = ..., /) -> None:
        if value is ...:
            self.__is_auto = True
            self.__value = 0.0
        elif isinstance(value, datetime.datetime):
            if value <= AxisBound.__min_exclusive_date or value > AxisBound.__max_date:
                raise ArgumentOutOfRangeException("datetime")
            self.__is_auto = False
            self.__value = _to_oa_date(value)
        else:
            self.__is_auto = False
            self.__value = float(value)

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not AxisBound:
            return False
        other = obj
        return self.__is_auto == other.__is_auto and (
            self.__is_auto or self.__value == other.__value
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        auto_hash = 1 if self.__is_auto else 0
        return _wrap32(_wrap32(auto_hash * 397) ^ _double_hash_code(self.__value))

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_auto(self) -> bool:
        return self.__is_auto

    def to_string(self) -> str:
        if self.__is_auto:
            return "Auto"
        if (self.__value > AxisBound.__min_exclusive_date_value) and (
            self.__value < AxisBound.__max_exclusive_date_value
        ):
            return (
                NumberFormatting.double(self.__value, "G", CultureInfo.current_culture)
                + " ("
                + DateTimeFormatting.format(
                    _from_oa_date(self.__value), "G", CultureInfo.current_culture
                )
                + ")"
            )
        return formatterpal.double_to_str(self.__value)

    def __str__(self) -> str:
        return self.to_string()

    @property
    def value(self) -> float:
        return self.__value

    @property
    def value_as_date(self) -> datetime.datetime:
        try:
            return _from_oa_date(self.__value)
        except ArgumentException:
            # The instance contains value that cannot be represented as date: return predetermined value.
            return datetime.datetime.min


AxisBound.Auto = AxisBound()


from inspect import getattr_static as _static

AxisBound.__init__ = _api.keywords(_static(AxisBound, '__init__'), False, [[], ['value'], ['datetime']])
