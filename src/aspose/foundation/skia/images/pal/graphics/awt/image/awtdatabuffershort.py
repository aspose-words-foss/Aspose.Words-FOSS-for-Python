from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image import awtdatabuffertype
else:
    awtdatabuffertype = _lazy_import(globals(), 'awtdatabuffertype', 'aspose.foundation.skia.images.pal.graphics.awt.image', 'awtdatabuffertype')


class AwtDataBufferShort(AwtDataBuffer):
    # Indexes are tested here, not left to Python, which counts a negative one
    # from the end. IndexError stands for .NET's IndexOutOfRangeException.
    def __init__(self, size: int, numBanks: int) -> None:
        super().__init__(awtdatabuffertype.AwtDataBufferType.Short, size, numBanks)
        self.__bankdata: list[list[int]] = [[0] * size for _ in range(numBanks)]
        self.__data: list[int] = self.__bankdata[0]

    @property
    def data(self) -> list[int]:
        return self.__data

    @overload
    def get_elem(self, i: int, /) -> int: ...
    @overload
    def get_elem(self, bank: int, i: int, /) -> int: ...
    def get_elem(self, i: int, i_2: int = ..., /) -> int:
        if i_2 is ...:
            pos = i + self._offset
            if not 0 <= pos < len(self.__data):
                raise IndexError("Index was outside the bounds of the array.")
            return self.__data[pos]
        bank = i
        if not 0 <= bank < len(self.__bankdata):
            raise IndexError("Index was outside the bounds of the array.")
        row = self.__bankdata[bank]
        if not 0 <= bank < len(self._offsets):
            raise IndexError("Index was outside the bounds of the array.")
        pos = i_2 + self._offsets[bank]
        if not 0 <= pos < len(row):
            raise IndexError("Index was outside the bounds of the array.")
        return row[pos]

    def set_elem(self, bank: int, i: int, val: int) -> None:
        if not 0 <= bank < len(self.__bankdata):
            raise IndexError("Index was outside the bounds of the array.")
        row = self.__bankdata[bank]
        if not 0 <= bank < len(self._offsets):
            raise IndexError("Index was outside the bounds of the array.")
        pos = i + self._offsets[bank]
        if not 0 <= pos < len(row):
            raise IndexError("Index was outside the bounds of the array.")
        row[pos] = ((val + 2**15) & 0xFFFF) - 2**15