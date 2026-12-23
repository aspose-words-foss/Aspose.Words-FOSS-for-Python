from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidilevel import BidiLevel
else:
    BidiLevel = _lazy_import(globals(), 'BidiLevel', 'aspose.foundation.bidi.bidilevel', 'BidiLevel')


class BidiLevelList:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, level: BidiLevel, /) -> None: ...
    @overload
    def __init__(self, levels: list[BidiLevel], /) -> None: ...
    @overload
    def __init__(self, levels: list[int], /) -> None: ...
    def __init__(self, level: BidiLevel | list[BidiLevel] | list[int] = ..., /) -> None:
        levels: list[BidiLevel]
        if level is ...:
            levels = []
        elif isinstance(level, list):
            # BidiLevel[] keeps the caller's list, as C# keeps the array; int[] is converted
            if all(isinstance(value, BidiLevel) for value in level):
                levels = level
            else:
                levels = [BidiLevel(value) for value in level]
        else:
            levels = [BidiLevel(level)]
        self.__levels: list[BidiLevel] = levels

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def equals(self, other: object, /) -> bool: ...
    @overload
    def equals(self, other: BidiLevelList, /) -> bool: ...
    def equals(self, other: object | BidiLevelList, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not BidiLevelList:
            return False
        if len(self.__levels) != len(other.__levels):
            return False
        for i in range(len(self.__levels)):
            if self.__levels[i] != other.__levels[i]:
                return False
        return True

    def get_hash_code(self) -> int:
        # unchecked 32-bit arithmetic, as the C# does it
        hash_code = -1220689852 & 0xFFFFFFFF
        for i in range(len(self.__levels)):
            hash_code = (hash_code * -1521134295 + int(self.__levels[i])) & 0xFFFFFFFF
        return hash_code - 0x100000000 if hash_code >= 0x80000000 else hash_code

    @property
    def length(self) -> int:
        return len(self.__levels)

    def __getitem__(self, index: int) -> BidiLevel:
        # C# raises IndexOutOfRangeException; a negative index must not count from the end
        if not (0 <= index < len(self.__levels)):
            raise IndexError("Index was outside the bounds of the array.")
        return self.__levels[index]