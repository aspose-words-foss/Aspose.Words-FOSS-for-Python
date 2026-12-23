from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
else:
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')


class AwtDataBufferInt(AwtDataBuffer):
    # Bounds are tested by hand, as .NET tests them: a negative index raises, it does not wrap.

    @overload
    def __init__(self, size: int, numBanks: int, /) -> None: ...
    @overload
    def __init__(self, size: int, /) -> None: ...
    def __init__(self, size: int, numBanks: int = ..., /) -> None:
        if numBanks is ...:
            super().__init__(AwtDataBufferType.Int, size)
            data = [0] * size
            bankdata = [data]
        else:
            super().__init__(AwtDataBufferType.Int, size, numBanks)
            bankdata = [[0] * size for _ in range(numBanks)]
            data = bankdata[0]
        self.__bankdata: list[list[int]] = bankdata
        self.__data: list[int] = data

    @overload
    def get_elem(self, i: int, /) -> int: ...
    @overload
    def get_elem(self, bank: int, i: int, /) -> int: ...
    def get_elem(self, i: int, i_2: int = ..., /) -> int:
        if i_2 is ...:
            data = self.__data
            index = i + self._offset
        else:
            bank = i
            if not 0 <= bank < len(self.__bankdata):
                raise IndexError("Index was outside the bounds of the array.")
            data = self.__bankdata[bank]
            index = i_2 + self._offsets[bank]
        if not 0 <= index < len(data):
            raise IndexError("Index was outside the bounds of the array.")
        return data[index]

    def set_elem(self, bank: int, i: int, val: int) -> None:
        if not 0 <= bank < len(self.__bankdata):
            raise IndexError("Index was outside the bounds of the array.")
        data = self.__bankdata[bank]
        index = i + self._offsets[bank]
        if not 0 <= index < len(data):
            raise IndexError("Index was outside the bounds of the array.")
        data[index] = val

    def get_data(self) -> list[int]:
        return self.__data