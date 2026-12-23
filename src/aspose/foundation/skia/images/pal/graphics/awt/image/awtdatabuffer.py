from __future__ import annotations
import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    AwtDataBufferType = _lazy_import(globals(), 'AwtDataBufferType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype', 'AwtDataBufferType')


class AwtDataBuffer:
    __data_type_size: list[int] = [8, 16, 16, 32, 32, 64]

    @overload
    def __init__(self, dataType: AwtDataBufferType, size: int, /) -> None: ...
    @overload
    def __init__(self, dataType: AwtDataBufferType, size: int, numBanks: int, /) -> None: ...
    def __init__(self, dataType: AwtDataBufferType, size: int, numBanks: int = ..., /) -> None:
        if numBanks is ...:
            numBanks = 1
        self._data_type: AwtDataBufferType = dataType
        self._banks: int = numBanks
        self._offset: int = 0
        self._size: int = size
        self._offsets: list[int] = [0] * self._banks

    @staticmethod
    def get_data_type_size(type: AwtDataBufferType) -> int:
        if type < AwtDataBufferType.Byte or type > AwtDataBufferType.Double:
            raise ArgumentException("Unknown data type " + type.name)
        return AwtDataBuffer.__data_type_size[int(type)]

    @overload
    def get_elem(self, bank: int, i: int, /) -> int: ...
    @overload
    def get_elem(self, i: int, /) -> int: ...
    def get_elem(self, bank: int, i: int = ..., /) -> int:
        # get_elem(i) is get_elem(0, i); the two-argument form is abstract.
        if i is ...:
            return self.get_elem(0, bank)
        raise NotImplementedError

    def get_elem_double(self, bank: int, i: int) -> float:
        return float(self.get_elem(bank, i))

    def get_elem_float(self, bank: int, i: int) -> float:
        # C# (float) rounds to single precision; a float32 round trip does the same.
        return struct.unpack("f", struct.pack("f", float(self.get_elem(bank, i))))[0]

    @overload
    def set_elem(self, bank: int, i: int, val: int, /) -> None: ...
    @overload
    def set_elem(self, i: int, val: int, /) -> None: ...
    def set_elem(self, bank: int, i: int, val: int = ..., /) -> None:
        # set_elem(i, val) is set_elem(0, i, val); the three-argument form is abstract.
        if val is ...:
            self.set_elem(0, bank, i)
            return
        raise NotImplementedError

    @property
    def size(self) -> int:
        return self._size