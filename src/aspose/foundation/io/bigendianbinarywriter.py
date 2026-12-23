from __future__ import annotations
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from dotnet.encoding import BinaryWriter
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')


class BigEndianBinaryWriter:
    def __init__(self, stream: typing.IO[bytes]) -> None:
        self.__writer: BinaryWriter = BinaryWriter(stream)

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self.__writer.base_stream

    def flush(self) -> None:
        self.__writer.flush()

    def write_byte(self, value: int) -> None:
        self.__writer.write_byte(value & 0xFF)

    @overload
    def write_bytes(self, buffer: list[int], index: int, count: int, /) -> None: ...
    @overload
    def write_bytes(self, buffer: list[int], /) -> None: ...
    def write_bytes(self, buffer: list[int], index: int = ..., count: int = ..., /) -> None:
        if index is ... and count is ...:
            self.__writer.write_bytes(buffer, 0, len(buffer))
        else:
            self.__writer.write_bytes(buffer, index, count)

    def write_int_16(self, value: int) -> None:
        short_value = ((value + 0x8000) & 0xFFFF) - 0x8000
        swapped = bitutil.swap_int_16(short_value)
        self.__writer.write_int_16(((swapped + 0x8000) & 0xFFFF) - 0x8000)

    def write_int_32(self, value: int) -> None:
        swapped = bitutil.swap_int_32(value)
        self.__writer.write_int_32(((swapped + 0x80000000) & 0xFFFFFFFF) - 0x80000000)

    def write_int_64(self, value: int) -> None:
        self.__writer.write_int_64(bitutil.swap_int_64(value))

    def write_s_byte(self, value: int) -> None:
        self.__writer.write_s_byte(((value + 0x80) & 0xFF) - 0x80)

    def write_u_int_16(self, value: int) -> None:
        self.__writer.write_u_int_16(bitutil.swap_u_int_16(value & 0xFFFF))

    def write_u_int_24(self, value: int) -> None:
        b0 = ((value & 0xFF0000) >> 16) & 0xFF
        b1 = ((value & 0x00FF00) >> 8) & 0xFF
        b2 = (value & 0x0000FF) & 0xFF
        self.__writer.write_byte(b0)
        self.__writer.write_byte(b1)
        self.__writer.write_byte(b2)

    def write_u_int_32(self, value: int) -> None:
        swapped = bitutil.swap_u_int_32(value)
        self.__writer.write_int_32(((swapped + 0x80000000) & 0xFFFFFFFF) - 0x80000000)