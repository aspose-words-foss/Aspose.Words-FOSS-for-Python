from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import streams
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


class BigEndianBinaryReader:
    def __init__(self, stream: typing.IO[bytes]) -> None:
        self.__reader: BinaryReader = BinaryReader(stream)

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self.__reader.base_stream

    @property
    def is_end_of_stream(self) -> bool:
        return self.base_stream.tell() == streams.length(self.base_stream)

    def read(self, buffer: list[int], index: int, count: int) -> int:
        return self.__reader.read(buffer, index, count)

    def read_byte(self) -> int:
        return self.__reader.read_byte()

    def read_byte_chars(self, count: int) -> list[str]:
        if count < 0:
            # new char[count] throws OverflowException for a negative count
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        chars = ["\x00"] * count
        for i in range(len(chars)):
            chars[i] = chr(self.__reader.read_byte() & 0xFFFF)
        return chars

    def read_bytes(self, count: int) -> list[int]:
        return self.__reader.read_bytes(count)

    def read_int_16(self) -> int:
        return bitutil.swap_int_16(self.__reader.read_int_16())

    def read_int_32(self) -> int:
        return bitutil.swap_int_32(self.__reader.read_int_32())

    def read_int_64(self) -> int:
        return bitutil.swap_int_64(self.__reader.read_int_64())

    def read_s_byte(self) -> int:
        return self.__reader.read_s_byte()

    def read_u_int_16(self) -> int:
        return bitutil.swap_u_int_16(self.__reader.read_u_int_16())

    def read_u_int_24(self) -> int:
        data = self.__reader.read_bytes(3)
        value = 0
        multiplier = 1
        # after a short read data[i] raises IndexError (C#: IndexOutOfRangeException)
        for i in range(2, -1, -1):
            value += data[i] * multiplier
            multiplier <<= 8
        return value

    def read_u_int_32(self) -> int:
        return bitutil.swap_u_int_32(self.__reader.read_u_int_32())