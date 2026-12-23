from __future__ import annotations
import math
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image import awtdatabuffertype
else:
    awtdatabuffertype = _lazy_import(globals(), 'awtdatabuffertype', 'aspose.foundation.skia.images.pal.graphics.awt.image', 'awtdatabuffertype')


def _double_to_int32(value: float) -> int:
    # C# (int)double: truncates toward zero and saturates; NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


def _checked_index(xs: list, index: int) -> int:
    # The C# array access: an index outside 0..Length-1 fails, a negative one too.
    if not 0 <= index < len(xs):
        raise IndexError("Index was outside the bounds of the array.")
    return index


class AwtDataBufferDouble(AwtDataBuffer):
    def __init__(self, size: int, numBanks: int) -> None:
        super().__init__(awtdatabuffertype.AwtDataBufferType.Double, size, numBanks)
        self.__bankdata: list[list[float]] = [[0.0] * size for _ in range(numBanks)]
        self.__data: list[float] = self.__bankdata[0]

    @property
    def data(self) -> list[float]:
        return self.__data

    @overload
    def get_elem(self, bank: int, i: int, /) -> int: ...
    @overload
    def get_elem(self, i: int, /) -> int: ...
    def get_elem(self, bank: int, i: int = ..., /) -> int:
        if i is ...:
            # GetElem(int i): mData[i + mOffset]; the one index arrives as bank.
            index = _checked_index(self.__data, bank + self._offset)
            return _double_to_int32(self.__data[index])
        # GetElem(int bank, int i): mBankdata[bank][i + mOffsets[bank]]
        row = self.__bankdata[_checked_index(self.__bankdata, bank)]
        offset = self._offsets[bank]
        return _double_to_int32(row[_checked_index(row, i + offset)])

    def set_elem(self, bank: int, i: int, val: int) -> None:
        # SetElem(int bank, int i, int val): mBankdata[bank][i + mOffsets[bank]] = (double)val
        row = self.__bankdata[_checked_index(self.__bankdata, bank)]
        offset = self._offsets[bank]
        row[_checked_index(row, i + offset)] = float(val)