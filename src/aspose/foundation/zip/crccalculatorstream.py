from __future__ import annotations

import typing
from typing import overload

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.crc32 import CRC32
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotImplementedException
else:
    CRC32 = _lazy_import(globals(), 'CRC32', 'aspose.foundation.zip.crc32', 'CRC32')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class CrcCalculatorStream(Stream):
    __unset_length_limit: int = -99

    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], leaveOpen: bool, /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], length: int, /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], length: int, leaveOpen: bool, /) -> None: ...

    @overload
    def __init__(self, leaveOpen: bool, length: int, stream: typing.IO[bytes], /) -> None: ...

    def __init__(self, stream: typing.IO[bytes] | bool, leaveOpen: bool | int = ..., leaveOpen_3: bool | typing.IO[bytes] = ..., /) -> None:
        # One body for the C# constructors: (stream), (stream, leaveOpen),
        # (stream, length), (stream, length, leaveOpen), and the private
        # (leaveOpen, length, stream), which the others chain to.
        super().__init__()
        if leaveOpen_3 is not ...:
            if isinstance(stream, bool):
                leave_open, length, inner = stream, leaveOpen, leaveOpen_3
            else:
                inner, length, leave_open = stream, leaveOpen, leaveOpen_3
                if length < 0:
                    raise ArgumentException("length")
        elif leaveOpen is not ...:
            if isinstance(leaveOpen, bool):
                inner, leave_open = stream, leaveOpen
                length = CrcCalculatorStream.__unset_length_limit
            else:
                inner, length, leave_open = stream, leaveOpen, True
                if length < 0:
                    raise ArgumentException("length")
        else:
            inner, leave_open = stream, True
            length = CrcCalculatorStream.__unset_length_limit
        self.__inner_stream: typing.IO[bytes] = inner
        self.__crc_32: CRC32 = CRC32()
        self.__length_limit: int = length
        self.__leave_open: bool = leave_open

    @property
    def can_read(self) -> bool:
        return self.__inner_stream.readable()

    @property
    def can_seek(self) -> bool:
        return self.__inner_stream.seekable()

    @property
    def can_write(self) -> bool:
        return self.__inner_stream.writable()

    def close(self) -> None:
        super().close()
        if not self.__leave_open:
            self.__inner_stream.close()

    @property
    def crc(self) -> int:
        return self.__crc_32.crc_32_result

    def dispose(self, disposing: bool) -> None:
        super().dispose(disposing)
        if disposing and not self.__leave_open:
            self.__inner_stream.close()

    def flush(self) -> None:
        self.__inner_stream.flush()

    @property
    def leave_open(self) -> bool:
        return self.__leave_open

    @leave_open.setter
    def leave_open(self, value: bool) -> None:
        self.__leave_open = value

    @property
    def length(self) -> int:
        if self.__length_limit == CrcCalculatorStream.__unset_length_limit:
            return streams.length(self.__inner_stream)
        else:
            return self.__length_limit

    @property
    def position(self) -> int:
        return self.__crc_32.total_bytes_read

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        bytes_to_read = count
        # A stream of a definite length gives no more than that length.
        if self.__length_limit != CrcCalculatorStream.__unset_length_limit:
            if self.__crc_32.total_bytes_read >= self.__length_limit:
                return 0  # EOF
            bytes_remaining = self.__length_limit - self.__crc_32.total_bytes_read
            if bytes_remaining < count:
                # (int)bytesRemaining: the narrowing cast keeps the low 32 bits.
                bytes_to_read = ((bytes_remaining + 2**31) & 0xFFFFFFFF) - 2**31
        n = streams.read(self.__inner_stream, buffer, offset, bytes_to_read)
        if n > 0:
            self.__crc_32.slurp_block(buffer, offset, n)
        return n

    def seek(self, offset: int, origin: int) -> int:
        raise NotImplementedException()

    def set_length(self, value: int) -> None:
        raise NotImplementedException()

    @property
    def total_bytes_slurped(self) -> int:
        return self.__crc_32.total_bytes_read

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        if count > 0:
            self.__crc_32.slurp_block(buffer, offset, count)
        streams.write(self.__inner_stream, buffer, offset, count)