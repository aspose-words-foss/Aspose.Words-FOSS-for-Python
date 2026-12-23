from __future__ import annotations
import typing

from aspose.foundation.io.bitbinaryiobase import BitBinaryIoBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class BitBinaryWriter(BitBinaryIoBase):
    def __init__(self, stream: typing.IO[bytes], useMsbFirstBitOrdering: bool) -> None:
        super().__init__(useMsbFirstBitOrdering)
        self.__writer: BinaryWriter = BinaryWriter(stream)

    def dispose(self) -> None:
        self.__writer.close()

    def flush(self) -> None:
        if self._current_buffer_position < 1:
            return

        self.write_cur_buffer()

    def set_current_bit_to_buffer(self, value: bool) -> None:
        self._buffer = bitutil.set_bit(self._buffer, self.get_current_mask(), value) & 0xFF

    def write_bit(self, value: bool) -> None:
        self.set_current_bit_to_buffer(value)

        self._current_buffer_position += 1
        if self._current_buffer_position < self._buffer_size:
            return

        self.write_cur_buffer()
        self.init_buffer()

    def write_cur_buffer(self) -> None:
        self.__writer.write_byte(self._buffer)
        self.__writer.flush()

    def write_value(self, value: int, numberOfBitsFromRight: int) -> None:
        # The C# byte and int overloads write the same bits: the low
        # numberOfBitsFromRight bits of value, most significant first. Python
        # cannot tell the two apart, so this def takes the wider range (0 to 31).
        if numberOfBitsFromRight == 0:
            return

        if numberOfBitsFromRight < 0 or numberOfBitsFromRight > 31:
            raise ArgumentOutOfRangeException("numberOfBitsFromRight")

        cur_bit = 1 << (numberOfBitsFromRight - 1)

        for _ in range(numberOfBitsFromRight):
            cur_bit_val = (value & cur_bit) != 0
            self.write_bit(cur_bit_val)
            cur_bit = cur_bit >> 1

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
