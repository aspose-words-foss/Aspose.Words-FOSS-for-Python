from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NullableChar:
    Null: NullableChar

    @overload
    def __init__(self, value: str, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: str = ..., /) -> None:
        if value is ...:
            self.__value: str = '\0'
            self.__has_value: bool = False
        else:
            self.__value: str = value
            self.__has_value: bool = True

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableChar, /) -> bool: ...
    @overload
    def equals(self, other: str, /) -> bool: ...
    def equals(self, other: object | NullableChar | str, /) -> bool:
        if isinstance(other, NullableChar):
            return self.has_value == other.has_value and self.__value == other.__value
        if isinstance(other, str):
            if not self.has_value:
                return False
            return self.__value == other
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        if not self.has_value:
            return 0
        code = ord(self.__value) | (ord(self.__value) << 16)
        code &= 0xFFFFFFFF
        return code - 0x100000000 if code >= 0x80000000 else code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_value_or_default(self) -> str: ...
    @overload
    def get_value_or_default(self, defaultValue: str, /) -> str: ...
    def get_value_or_default(self, defaultValue: str = ..., /) -> str:
        if defaultValue is ...:
            return self.__value
        return self.__value if self.has_value else defaultValue

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> str:
        if not self.has_value:
            raise InvalidOperationException("NullableChar doesn't have a value.")
        return self.__value


NullableChar.Null = NullableChar()