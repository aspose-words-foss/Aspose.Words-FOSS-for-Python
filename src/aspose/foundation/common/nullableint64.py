from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableInt64:
    Null: NullableInt64

    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: int = ..., /) -> None:
        # The parameterless constructor C# gives every struct leaves both fields zero.
        self.__value: int = 0 if value is ... else value
        self.__has_value: bool = value is not ...

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableInt64, /) -> bool: ...
    @overload
    def equals(self, other: int, /) -> bool: ...
    def equals(self, other: object | NullableInt64 | int, /) -> bool:
        if isinstance(other, NullableInt64):
            return self.__has_value == other.__has_value and self.__value == other.__value
        # A bool is not a long in C#, so it is not compared as one.
        if isinstance(other, int) and not isinstance(other, bool):
            return self.__has_value and self.__value == other
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        if not self.__has_value:
            return 0
        # .NET's Int64.GetHashCode: the low 32 bits XOR the high 32 bits, both as int32.
        low = self.__value & 0xFFFFFFFF
        high = (self.__value >> 32) & 0xFFFFFFFF
        if low >= 0x80000000:
            low -= 0x100000000
        if high >= 0x80000000:
            high -= 0x100000000
        return low ^ high

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> int: ...
    @overload
    def get_value_or_default(self, defaultValue: int, /) -> int: ...
    def get_value_or_default(self, defaultValue: int = ..., /) -> int:
        if defaultValue is ...:
            return self.__value
        return self.__value if self.__has_value else defaultValue

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> int:
        if not self.__has_value:
            raise InvalidOperationException("NullableInt64 doesn't have a value.")
        return self.__value


# The static field Null = new NullableInt64(), set once the class exists.
NullableInt64.Null = NullableInt64()