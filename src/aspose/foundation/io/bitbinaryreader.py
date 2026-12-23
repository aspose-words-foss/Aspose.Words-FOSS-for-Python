from __future__ import annotations
import typing

from aspose.foundation.io.bitbinaryiobase import BitBinaryIoBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from dotnet.encoding import BinaryReader
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import NotSupportedException
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')


class BitBinaryReader(BitBinaryIoBase):
    def __init__(self, stream: typing.IO[bytes], useMsbFirstBitOrdering: bool) -> None:
        super().__init__(useMsbFirstBitOrdering)
        self.__reader: BinaryReader = BinaryReader(stream)

    def dispose(self) -> None:
        self.__reader.close()

    def get_current_bit_from_buffer(self) -> bool:
        return bitutil.is_set_byte(self._buffer, self.get_current_mask())

    def read_bit(self) -> bool:
        if self._current_buffer_position == 0:
            # C# (byte) cast: the low eight bits of what ReadByte gives
            self._buffer = self.__reader.read_byte() & 0xFF

        result = self.get_current_bit_from_buffer()

        self._current_buffer_position += 1
        if self._current_buffer_position == self._buffer_size:
            self._current_buffer_position = 0

        return result

    def read_unsigned_value(self, length: int) -> int:
        # kvk: I'm not quite sure how to implement reading of values with LSB ordering.
        # While it is not required just throw NotSupportedException.
        if not self._use_msb_first_bit_ordering:
            raise NotSupportedException("Reading LSB ordered values is not supported.")

        if length < 0 or length > 63:
            raise ArgumentOutOfRangeException("length")

        if length == 0:
            return 0

        value = 0
        # C# `1 << (length - 1)` is an int shift: the count is masked to 5 bits, and
        # the int result is widened to long as it is, so 1 << 31 is -2147483648.
        mask = 1 << ((length - 1) & 31)
        if mask >= 0x80000000:
            mask -= 0x100000000
        for _ in range(length):
            value += mask if self.read_bit() else 0
            mask = mask >> 1

        return value

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
