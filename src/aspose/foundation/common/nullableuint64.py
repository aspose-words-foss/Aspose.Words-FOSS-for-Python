from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableUInt64:
    Null: NullableUInt64

    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: int = ..., /) -> None:
        self.__value: int = 0
        self.__has_value: bool = False
        if value is not ...:
            self.__value = value
            self.__has_value = True

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableUInt64, /) -> bool: ...
    @overload
    def equals(self, other: int, /) -> bool: ...
    def equals(self, other: object | NullableUInt64 | int, /) -> bool:
        if isinstance(other, NullableUInt64):
            return (self.__has_value == other.__has_value) and (self.__value == other.__value)
        if isinstance(other, int) and not isinstance(other, bool):
            if not self.__has_value:
                return False
            return self.__value == other
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        if not self.__has_value:
            return 0
        code = (self.__value & 0xFFFFFFFF) ^ ((self.__value >> 32) & 0xFFFFFFFF)
        if code >= 0x80000000:
            code -= 0x100000000
        return code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> int: ...
    @overload
    def get_value_or_default(self, defaultValue: int, /) -> int: ...
    def get_value_or_default(self, defaultValue: int = ..., /) -> int:
        if defaultValue is ...:
            return self.__value
        if not self.__has_value:
            return defaultValue
        return self.__value

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> int:
        if not self.__has_value:
            raise InvalidOperationException("NullableUInt64 doesn't have a value.")
        return self.__value


NullableUInt64.Null = NullableUInt64()