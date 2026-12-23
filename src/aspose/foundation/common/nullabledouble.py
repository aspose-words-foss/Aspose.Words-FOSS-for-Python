from __future__ import annotations

import math
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableDouble:
    """A nullable double, a value type with no mutators: copying it changes nothing."""

    Null: NullableDouble

    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: float = ..., /) -> None:
        self.__value: float = 0.0
        self.__has_value: bool = False
        if value is not ...:
            self.__value = float(value)
            self.__has_value = True

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableDouble, /) -> bool: ...
    @overload
    def equals(self, other: float, /) -> bool: ...
    def equals(self, other: object | NullableDouble | float, /) -> bool:
        if isinstance(other, NullableDouble):
            return self.__has_value == other.__has_value and self.__value == other.__value
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            if not self.__has_value:
                return False
            number = float(other)
            return self.__value == number or (math.isnan(self.__value) and math.isnan(number))
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        if not self.__has_value:
            return 0
        # as Double.GetHashCode: every NaN and both zeros hash alike, then the two halves fold
        bits = struct.unpack("<Q", struct.pack("<d", self.__value))[0]
        if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
            bits &= 0x7FF0000000000000
        folded = (bits ^ (bits >> 32)) & 0xFFFFFFFF
        return folded - 0x100000000 if folded & 0x80000000 else folded

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> float: ...
    @overload
    def get_value_or_default(self, defaultValue: float, /) -> float: ...
    def get_value_or_default(self, defaultValue: float = ..., /) -> float:
        if defaultValue is ...:
            return self.__value
        if not self.__has_value:
            return float(defaultValue)
        return self.__value

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> float:
        if not self.__has_value:
            raise InvalidOperationException("NullableDouble doesn't have a value.")
        return self.__value

    @classmethod
    def _static_init(cls) -> None:
        cls.Null = cls()


NullableDouble._static_init()