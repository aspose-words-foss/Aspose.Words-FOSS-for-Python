from __future__ import annotations

from typing import overload


class PsCMapEntry:
    def __init__(self, charCode: int, index: int) -> None:
        self.__char_code: int = charCode
        self.__index: int = index

    @property
    def char_code(self) -> int:
        return self.__char_code

    @property
    def index(self) -> int:
        return self.__index

    @overload
    def compare_to(self, other: PsCMapEntry, /) -> int: ...
    @overload
    def compare_to(self, obj: object, /) -> int: ...
    def compare_to(self, other: PsCMapEntry | object, /) -> int:
        # CompareTo(object) gives 1 for null; one Python def serves both overloads.
        if other is None:
            return 1
        if not isinstance(other, PsCMapEntry):
            raise TypeError(
                f"Unable to cast object of type '{type(other).__name__}' "
                "to type 'Aspose.Fonts.Ps.PsCMapEntry'."
            )
        # Int32.CompareTo: -1, 0 or 1 by the order of the indices.
        if self.index < other.index:
            return -1
        if self.index > other.index:
            return 1
        return 0