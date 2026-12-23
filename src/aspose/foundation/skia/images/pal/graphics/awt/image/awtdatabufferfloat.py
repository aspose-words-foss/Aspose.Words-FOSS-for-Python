from __future__ import annotations
import math
import struct
from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffer import AwtDataBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
else:
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')


def _check_index(index: int, length: int) -> int:
    """Index an array the way C# does: 0 <= index < length, else an exception."""
    if index < 0 or index >= length:
        raise IndexError("Index was outside the bounds of the array.")
    return index


def _check_length(length: int) -> int:
    """Create an array the way C# does: a negative length is an overflow."""
    if length < 0:
        raise OverflowError("Arithmetic operation resulted in an overflow.")
    return length


def _to_float32(value: int) -> float:
    """C# (float)int: the nearest single-precision value."""
    return struct.unpack("<f", struct.pack("<f", float(value)))[0]


def _to_int32(value: float) -> int:
    """C# (int)float: truncates toward zero and saturates; NaN gives 0."""
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


class AwtDataBufferFloat(AwtDataBuffer):
    def __init__(self, size: int, numBanks: int) -> None:
        super().__init__(AwtDataBufferType.Float, size, numBanks)
        bankdata: list[list[float]] = []
        for _ in range(_check_length(numBanks)):
            bankdata.append([0.0] * _check_length(size))
        self.__bankdata: list[list[float]] = bankdata
        self.__data: list[float] = self.__bankdata[_check_index(0, len(self.__bankdata))]

    @property
    def data(self) -> list[float]:
        return self.__data

    @overload
    def get_elem(self, i: int, /) -> int: ...
    @overload
    def get_elem(self, bank: int, i: int, /) -> int: ...
    def get_elem(self, i: int, i_2: int = ..., /) -> int:
        if i_2 is ...:
            # GetElem(int i): bank 0, read at the base offset.
            index = _check_index(i + self._offset, len(self.__data))
            return _to_int32(self.__data[index])
        # GetElem(int bank, int i): i is the bank, i_2 the element.
        bank, element = i, i_2
        bank_data = self.__bankdata[_check_index(bank, len(self.__bankdata))]
        offset = self._offsets[_check_index(bank, len(self._offsets))]
        index = _check_index(element + offset, len(bank_data))
        return _to_int32(bank_data[index])

    def set_elem(self, bank: int, i: int, val: int) -> None:
        bank_data = self.__bankdata[_check_index(bank, len(self.__bankdata))]
        offset = self._offsets[_check_index(bank, len(self._offsets))]
        index = _check_index(i + offset, len(bank_data))
        bank_data[index] = _to_float32(val)