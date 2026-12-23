from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableUInt32:
    # A value type whose fields are set only by the constructor. No instance changes
    # after it is built, so an assignment, an argument or a return value may share it
    # without a copy that anything could observe.

    Null: NullableUInt32

    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: int = ..., /) -> None:
        self.__has_value: bool = value is not ...
        self.__value: int = 0 if value is ... else value

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableUInt32, /) -> bool: ...
    @overload
    def equals(self, other: int, /) -> bool: ...
    def equals(self, other: object | NullableUInt32 | int, /) -> bool:
        if isinstance(other, NullableUInt32):
            return self.__has_value == other.__has_value and self.__value == other.__value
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
        # uint.GetHashCode() is (int)value: the same 32 bits read as a signed int
        if self.__value >= 0x8000_0000:
            return self.__value - 0x1_0000_0000
        return self.__value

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
            raise InvalidOperationException("NullableUInt32 doesn't have a value.")
        return self.__value


# public static readonly NullableUInt32 Null = new NullableUInt32();
NullableUInt32.Null = NullableUInt32()