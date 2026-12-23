from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableByte:
    Null: NullableByte

    @overload
    def __init__(self, value: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: int = ..., /) -> None:
        self.__value: int = 0 if value is ... else value
        self.__has_value: bool = value is not ...

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableByte, /) -> bool: ...
    @overload
    def equals(self, other: int, /) -> bool: ...
    def equals(self, other: object | NullableByte | int, /) -> bool:
        if isinstance(other, NullableByte):
            return self.__has_value == other.__has_value and self.__value == other.__value
        if isinstance(other, int) and not isinstance(other, bool):
            return self.__has_value and self.__value == other
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return 0 if not self.__has_value else self.__value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> int: ...
    @overload
    def get_value_or_default(self, defaultValue: int, /) -> int: ...
    def get_value_or_default(self, defaultValue: int = ..., /) -> int:
        if defaultValue is ...:
            return self.__value
        return defaultValue if not self.__has_value else self.__value

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> int:
        if not self.__has_value:
            raise InvalidOperationException("NullableByte doesn't have a value.")
        return self.__value


NullableByte.Null = NullableByte()