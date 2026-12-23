from __future__ import annotations
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
else:
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')

# C# raises IndexOutOfRangeException when an array is indexed outside its bounds,
# a negative index included; the port raises IndexError with the .NET 10 message.
_INDEX_OUT_OF_RANGE = "Index was outside the bounds of the array."


class AwtDataBufferUShort(AwtDataBuffer):
    @overload
    def __init__(self, size: int, numBanks: int, /) -> None: ...

    @overload
    def __init__(self, size: int, /) -> None: ...

    def __init__(self, size: int, numBanks: int = ..., /) -> None:
        if numBanks is ...:
            super().__init__(AwtDataBufferType.Ushort, size)
            self.__data: list[int] = [0] * size
            self.__bankdata: list[list[int]] = [self.__data]
        else:
            super().__init__(AwtDataBufferType.Ushort, size, numBanks)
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
            # GetElem(i): mData[i + mOffset], read as unsigned
            index = i + self._offset
            if not 0 <= index < len(self.__data):
                raise IndexError(_INDEX_OUT_OF_RANGE)
            return self.__data[index] & 0xFFFF
        # GetElem(bank, i): mBankdata[bank][i + mOffsets[bank]], read as unsigned
        bank = i
        if not 0 <= bank < len(self.__bankdata):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        index = i_2 + self._offsets[bank]
        bank_data = self.__bankdata[bank]
        if not 0 <= index < len(bank_data):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        return bank_data[index] & 0xFFFF

    def set_elem(self, bank: int, i: int, val: int) -> None:
        # mBankdata[bank][i + mOffsets[bank]] = (short)(val & 0xffff)
        if not 0 <= bank < len(self.__bankdata):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        index = i + self._offsets[bank]
        bank_data = self.__bankdata[bank]
        if not 0 <= index < len(bank_data):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        bank_data[index] = (((val & 0xFFFF) + 0x8000) & 0xFFFF) - 0x8000