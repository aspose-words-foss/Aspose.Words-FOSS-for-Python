from __future__ import annotations

import decimal
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

# Values are decimal.Decimal, as C# decimal is base-10 (rule cs.decimal); the
# annotations keep the spelling the signatures give, float.
# NullableDecimal has no mutator: its fields are set once, by the constructor,
# so a copy is the same value as the original and sharing one is copying it.


def _as_decimal(value: object) -> decimal.Decimal:
    if isinstance(value, decimal.Decimal):
        return value
    if isinstance(value, float):
        # repr is the shortest text that reads back as this float: the decimal
        # a C# literal such as 0.1m stands for. Decimal(float) would keep the
        # binary expansion instead.
        return decimal.Decimal(repr(value))
    return decimal.Decimal(value)


class NullableDecimal:
    Null: NullableDecimal

    @overload
    def __init__(self, value: float, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, value: float = ..., /) -> None:
        if value is ...:
            self.__value: float = decimal.Decimal(0)
            self.__has_value = False
        else:
            self.__value = _as_decimal(value)
            self.__has_value = True

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: NullableDecimal, /) -> bool: ...
    @overload
    def equals(self, other: float, /) -> bool: ...
    def equals(self, other: object | NullableDecimal | float, /) -> bool:
        if isinstance(other, NullableDecimal):
            return self.__has_value == other.__has_value and self.__value == other.__value
        if isinstance(other, bool) or not isinstance(other, (int, float, decimal.Decimal)):
            return False
        if not self.__has_value:
            return False
        return self.__value == _as_decimal(other)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return 0 if not self.__has_value else hash(self.__value)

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
            return _as_decimal(defaultValue)
        return self.__value

    @property
    def has_value(self) -> bool:
        return self.__has_value

    @property
    def value(self) -> float:
        if not self.__has_value:
            raise InvalidOperationException("NullableDecimal doesn't have a value.")
        return self.__value


NullableDecimal.Null = NullableDecimal()