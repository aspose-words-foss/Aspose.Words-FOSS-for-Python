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


class NullableSingle:
    """A nullable single-precision float: a value type that nothing changes after it is built, so a copy and the original may share the same data."""

    Null: NullableSingle

    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: float = ..., /) -> None:
        if value is ...:
            self.__value: float = 0.0
            self.__has_value: bool = False
        else:
            self.__value = float(value)
            self.__has_value = True

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableSingle, /) -> bool: ...
    @overload
    def equals(self, other: float, /) -> bool: ...
    def equals(self, other: object | NullableSingle | float, /) -> bool:
        if isinstance(other, NullableSingle):
            return self.__has_value == other.__has_value and self.__value == other.__value
        if isinstance(other, bool) or not isinstance(other, (int, float)):
            return False
        if not self.__has_value:
            return False
        number = float(other)
        return self.__value == number or (math.isnan(number) and math.isnan(self.__value))

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        if not self.__has_value:
            return 0
        try:
            bits = struct.unpack("<i", struct.pack("<f", self.__value))[0]
        except OverflowError:
            bits = -8388608 if self.__value < 0 else 0x7F800000
        if ((bits - 1) & 0x7FFFFFFF) >= 0x7F800000:
            bits &= 0x7F800000
        return bits

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> float: ...
    @overload
    def get_value_or_default(self, defaultValue: float, /) -> float: ...
    def get_value_or_default(self, defaultValue: float = ..., /) -> float:
        if defaultValue is ...:
            return self.__value
        return self.__value if self.__has_value else float(defaultValue)

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> float:
        if not self.__has_value:
            raise InvalidOperationException("NullableSingle doesn't have a value.")
        return self.__value

    @classmethod
    def _static_init(cls) -> None:
        cls.Null = cls()


NullableSingle._static_init()