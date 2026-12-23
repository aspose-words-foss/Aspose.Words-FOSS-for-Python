from __future__ import annotations
import builtins
import struct
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IOException
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IOException = _lazy_import(globals(), 'IOException', 'dotnet.exceptions', 'IOException')


class ImageStreamWriter:
    def __init__(self, isBigEndian: bool, stream: typing.IO[bytes]) -> None:
        self._big_endian_writer: BigEndianBinaryWriter = None
        self._writer: BinaryWriter = None
        if isBigEndian:
            self._big_endian_writer = BigEndianBinaryWriter(stream)
        else:
            self._writer = BinaryWriter(stream)
        self.__is_big_endian: bool = isBigEndian
        self._stream: typing.IO[bytes] = stream

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self._stream

    def flush(self) -> None:
        self._stream.flush()

    @property
    def position(self) -> int:
        return self._stream.tell()

    @position.setter
    def position(self, value: int) -> None:
        self._stream.seek(value)

    def seek(self, position: int) -> None:
        self._stream.seek(position)

    def skip_bytes(self, offset: int) -> None:
        self._stream.seek(self._stream.tell() + offset)

    def write(self, b: list[int], off: int, numBytes: int) -> None:
        try:
            streams.write(self._stream, b, off, numBytes)
        except Exception:
            raise IOException() from None

    def write_byte(self, val: int) -> None:
        if self.__is_big_endian:
            self._big_endian_writer.write_byte(val & 0xFF)
        else:
            self._writer.write_byte(val & 0xFF)

    def write_bytes(self, val: list[int]) -> None:
        if self.__is_big_endian:
            self._big_endian_writer.write_bytes(val)
        else:
            self._writer.write_bytes(val)

    def write_chars(self, c: list[str], off: int, len: int) -> None:
        # Fix 4430357 - if off + len < 0, overflow occurred
        if off < 0 or len < 0 or off + len > builtins.len(c) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > c.length!")
        b = [0] * (len * 2)
        boff = 0
        shifts = (8, 0) if self.__is_big_endian else (0, 8)
        for i in range(len):
            v = ord(c[off + i])
            for shift in shifts:
                b[boff] = (v >> shift) & 0xFF
                boff += 1
        streams.write(self._stream, b, 0, len * 2)

    def write_doubles(self, d: list[float], off: int, len: int) -> None:
        # Fix 4430357 - if off + len < 0, overflow occurred
        if off < 0 or len < 0 or off + len > builtins.len(d) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > d.length!")
        b = [0] * (len * 8)
        boff = 0
        if self.__is_big_endian:
            shifts = (56, 48, 40, 32, 24, 16, 8, 0)
        else:
            shifts = (0, 8, 16, 24, 32, 40, 48, 56)
        for i in range(len):
            v = struct.unpack(">q", struct.pack(">d", d[off + i]))[0]
            for shift in shifts:
                b[boff] = (v >> shift) & 0xFF
                boff += 1
        streams.write(self._stream, b, 0, len * 8)

    def write_floats(self, f: list[float], off: int, len: int) -> None:
        # Fix 4430357 - if off + len < 0, overflow occurred
        if off < 0 or len < 0 or off + len > builtins.len(f) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > f.length!")
        b = [0] * (len * 4)
        boff = 0
        shifts = (24, 16, 8, 0) if self.__is_big_endian else (0, 8, 16, 24)
        for i in range(len):
            v = struct.unpack(">i", struct.pack(">f", f[off + i]))[0]
            for shift in shifts:
                b[boff] = (v >> shift) & 0xFF
                boff += 1
        streams.write(self._stream, b, 0, len * 4)

    def write_int(self, val: int) -> None:
        if self.__is_big_endian:
            self._big_endian_writer.write_int_32(val)
        else:
            self._writer.write_int_32(val)

    def write_ints(self, i: list[int], off: int, len: int) -> None:
        # Fix 4430357 - if off + len < 0, overflow occurred
        if off < 0 or len < 0 or off + len > builtins.len(i) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > i.length!")
        b = [0] * (len * 4)
        boff = 0
        shifts = (24, 16, 8, 0) if self.__is_big_endian else (0, 8, 16, 24)
        for j in range(len):
            v = i[off + j]
            for shift in shifts:
                b[boff] = (v >> shift) & 0xFF
                boff += 1
        streams.write(self._stream, b, 0, len * 4)

    def write_short(self, size: int) -> None:
        if self.__is_big_endian:
            self._big_endian_writer.write_int_16(size)
        else:
            self._writer.write_int_16(((size + 0x8000) & 0xFFFF) - 0x8000)

    def write_shorts(self, s: list[int], off: int, len: int) -> None:
        # Fix 4430357 - if off + len < 0, overflow occurred
        if off < 0 or len < 0 or off + len > builtins.len(s) or off + len < 0:
            raise ArgumentOutOfRangeException("off < 0 || len < 0 || off + len > s.length!")
        b = [0] * (len * 2)
        boff = 0
        shifts = (8, 0) if self.__is_big_endian else (0, 8)
        for i in range(len):
            v = s[off + i]
            for shift in shifts:
                b[boff] = (v >> shift) & 0xFF
                boff += 1
        streams.write(self._stream, b, 0, len * 2)