from __future__ import annotations
import typing

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class CountingStream(Stream):
    def __init__(self, s: typing.IO[bytes]) -> None:
        super().__init__()
        self.__s: typing.IO[bytes] = s
        self.__bytes_written: int = 0
        self.__bytes_read: int = 0

    def adjust(self, delta: int) -> None:
        self.__bytes_written -= delta
        if self.__bytes_written < 0:
            raise InvalidOperationException()

        counting_stream = self.__s
        if isinstance(counting_stream, CountingStream):
            counting_stream.adjust(delta)

    @property
    def bytes_written(self) -> int:
        return self.__bytes_written

    @property
    def can_read(self) -> bool:
        return self.__s.readable()

    @property
    def can_seek(self) -> bool:
        return self.__s.seekable()

    @property
    def can_write(self) -> bool:
        return self.__s.writable()

    def flush(self) -> None:
        self.__s.flush()

    @property
    def length(self) -> int:
        return streams.length(self.__s)

    @property
    def position(self) -> int:
        return self.__s.tell()

    @position.setter
    def position(self, value: int) -> None:
        self.__s.seek(value, 0)

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        n = streams.read(self.__s, buffer, offset, count)
        self.__bytes_read += n
        return n

    def seek(self, offset: int, origin: int) -> int:
        return self.__s.seek(offset, origin)

    def set_length(self, value: int) -> None:
        streams.set_length(self.__s, value)

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        streams.write(self.__s, buffer, offset, count)
        self.__bytes_written += count