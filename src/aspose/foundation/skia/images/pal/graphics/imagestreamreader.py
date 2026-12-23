from __future__ import annotations
import builtins
import struct
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from dotnet.encoding import BinaryReader
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class ImageStreamReader:
    def __init__(self, isBigEndianByteOrder: bool, stream: typing.IO[bytes]) -> None:
        self.__stream: typing.IO[bytes] = stream
        self.__binary_reader: BinaryReader = None
        self.__big_endian_binary_reader: BigEndianBinaryReader = None
        if isBigEndianByteOrder:
            self.__big_endian_binary_reader = BigEndianBinaryReader(stream)
        else:
            self.__binary_reader = BinaryReader(stream)

    def read(self, b: list[int], off: int, len: int) -> int:
        if self.__big_endian_binary_reader is not None:
            result = self.__big_endian_binary_reader.read(b, off, len)
        else:
            result = self.__binary_reader.read(b, off, len)
        return result

    def read_double(self) -> float:
        if self.__big_endian_binary_reader is not None:
            # As in the C#, this branch reads mBinaryReader, which is None here.
            bits = bitutil.swap_int_64(self.__binary_reader.read_int_64()) & 0xFFFFFFFFFFFFFFFF
            # BitConverter.Int64BitsToDouble: the same 64 bits, read as a double.
            result = struct.unpack('<d', struct.pack('<Q', bits))[0]
        else:
            result = self.__binary_reader.read_double()
        return result

    def read_float(self) -> float:
        if self.__big_endian_binary_reader is not None:
            # As in the C#, this branch reads mBinaryReader, which is None here.
            result = mathutil.int_bits_to_float(
                bitutil.swap_int_32(self.__binary_reader.read_int_32()))
        else:
            result = self.__binary_reader.read_single()
        return result

    @overload
    def read_fully(self, b: list[int], /) -> None: ...
    @overload
    def read_fully(self, b: list[int], off: int, len: int, /) -> None: ...
    def read_fully(self, b: list[int], off: int = ..., len: int = ..., /) -> None:
        if off is ...:
            off = 0
        if len is ...:
            len = builtins.len(b)
        if off < 0 or len < 0 or off + len > builtins.len(b) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > b.Length!")
        while len > 0:
            nbytes = self.read(b, off, len)
            # BinaryReader never returns a negative count: stop at zero instead of throwing.
            if nbytes <= 0:
                break
            off += nbytes
            len -= nbytes

    def read_int(self) -> int:
        if self.__big_endian_binary_reader is not None:
            result = self.__big_endian_binary_reader.read_int_32()
        else:
            result = self.__binary_reader.read_int_32()
        return result

    def read_short(self) -> int:
        if self.__big_endian_binary_reader is not None:
            result = self.__big_endian_binary_reader.read_int_16()
        else:
            result = self.__binary_reader.read_int_16()
        return result

    def read_unsigned_int(self) -> int:
        if self.__big_endian_binary_reader is not None:
            result = self.__big_endian_binary_reader.read_int_32()
        else:
            result = self.__binary_reader.read_int_32()
        return result & 0xFFFFFFFF

    def read_unsigned_short(self) -> int:
        if self.__big_endian_binary_reader is not None:
            result = self.__big_endian_binary_reader.read_int_16()
        else:
            result = self.__binary_reader.read_int_16()
        return result & 0xFFFF

    def seek(self, startPos: int) -> None:
        self.__stream.seek(startPos)

    def skip_bytes(self, i: int) -> None:
        self.__stream.seek(self.__stream.tell() + i)

    @property
    def stream_position(self) -> int:
        return self.__stream.tell()