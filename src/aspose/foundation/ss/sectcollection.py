from __future__ import annotations
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.collections.auto.longlist import LongList
    from aspose.foundation.ss import sector
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    LongList = _lazy_import(globals(), 'LongList', 'aspose.foundation.collections.auto.longlist', 'LongList')
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')


def _to_int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _divide(dividend: int, divisor: int) -> int:
    quotient = abs(dividend) // abs(divisor)
    return quotient if (dividend < 0) == (divisor < 0) else -quotient


class SectCollection:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    def __init__(self, stream: typing.IO[bytes] = ..., /) -> None:
        self.__items: LongList = LongList()
        if stream is not ...:
            stream.seek(0)
            length = _to_int32(streams.length(stream))
            self.read(stream, _divide(length, sector.EntrySize))

    def add(self, value: int) -> None:
        self.__items.add(value)

    @property
    def count(self) -> int:
        return self.__items.count

    def read(self, stream: typing.IO[bytes], entries: int) -> None:
        reader = BinaryReader(stream, Encoding.unicode)
        new_count = self.__items.count + entries
        if self.__items.capacity < new_count:
            self.__items.capacity = new_count
        for _ in range(entries):
            self.__items.add(reader.read_u_int_32())

    def to_memory_stream(self) -> MemoryStream:
        stream = MemoryStream()
        writer = BinaryWriter(stream, Encoding.unicode)
        for i in range(self.__items.count):
            writer.write_u_int_32(self[i])
        return stream

    def __getitem__(self, index: int) -> int:
        return self.__items[_to_int32(index)] & 0xFFFFFFFF

    def __setitem__(self, index: int, value: int) -> None:
        self.__items[_to_int32(index)] = value