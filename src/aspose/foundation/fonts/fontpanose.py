from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


class FontPanose:
    __panose_length: int = 10
    ValueAny: int = 0
    ValueNoFit: int = 1
    Empty: FontPanose

    def __init__(self, values: list[int]) -> None:
        if values is None:
            values = [0] * self.__panose_length
        if len(values) != self.__panose_length:
            values = [0] * self.__panose_length
        self.__values: list[int] = values

    @overload
    def equals(self, other: FontPanose, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: FontPanose | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return arrayutil.is_array_equal(self.values, other.values)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = 0
        for value in self.__values:
            hash_code = (((hash_code * 397) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
            hash_code = hash_code ^ value
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def values(self) -> list[int]:
        return self.__values


FontPanose.Empty = FontPanose([0] * FontPanose._FontPanose__panose_length)