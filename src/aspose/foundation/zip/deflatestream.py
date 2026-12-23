from __future__ import annotations
import typing
from typing import overload

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import compressionlevel
    from aspose.foundation.zip import zlibbasestream
    from aspose.foundation.zip import zlibconstants
    from aspose.foundation.zip import zlibexception
    from aspose.foundation.zip import zlibstreamflavor
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from dotnet.exceptions import NotImplementedException
    from dotnet.exceptions import ObjectDisposedException
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.zlibbasestream import ZlibBaseStream
else:
    compressionlevel = _lazy_import(globals(), 'compressionlevel', 'aspose.foundation.zip', 'compressionlevel')
    zlibbasestream = _lazy_import(globals(), 'zlibbasestream', 'aspose.foundation.zip', 'zlibbasestream')
    zlibconstants = _lazy_import(globals(), 'zlibconstants', 'aspose.foundation.zip', 'zlibconstants')
    zlibexception = _lazy_import(globals(), 'zlibexception', 'aspose.foundation.zip', 'zlibexception')
    zlibstreamflavor = _lazy_import(globals(), 'zlibstreamflavor', 'aspose.foundation.zip', 'zlibstreamflavor')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')


class DeflateStream(Stream):
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, leaveOpen: bool, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel, leaveOpen: bool, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel | bool = ..., leaveOpen: bool = ..., /) -> None:
        super().__init__()
        self.__disposed: bool = False
        if isinstance(level, bool):
            # DeflateStream(stream, mode, leaveOpen): the third argument is leaveOpen
            leaveOpen = level
            level = ...
        if level is ...:
            level = compressionlevel.CompressionLevel.Default
        if leaveOpen is ...:
            leaveOpen = False
        self._baseStream: ZlibBaseStream = zlibbasestream.ZlibBaseStream(
            stream, mode, level, zlibstreamflavor.ZlibStreamFlavor.DEFLATE, leaveOpen)

    @property
    def buffer_size(self) -> int:
        return self._baseStream._bufferSize

    @buffer_size.setter
    def buffer_size(self, value: int) -> None:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        if self._baseStream._workingBuffer is not None:
            raise zlibexception.ZlibException("The working buffer is already set.")
        if value < zlibconstants.WorkingBufferSizeMin:
            raise zlibexception.ZlibException(
                "Don't be silly. {0} bytes?? Use a bigger buffer.".format(value))
        self._baseStream._bufferSize = value

    @property
    def can_read(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        return self._baseStream._stream.readable()

    @property
    def can_seek(self) -> bool:
        return False

    @property
    def can_write(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        return self._baseStream._stream.writable()

    def close(self) -> None:
        self.dispose(True)

    @staticmethod
    def compress_buffer(b: list[int]) -> list[int]:
        return zlibbasestream.ZlibBaseStream.compress_buffer(b, DeflateStream)

    @staticmethod
    def compress_string(s: str) -> list[int]:
        return zlibbasestream.ZlibBaseStream.compress_string(s, DeflateStream)

    def dispose(self, disposing: bool) -> None:
        super().dispose(disposing)
        if not self.__disposed:
            if disposing and (self._baseStream is not None):
                self._baseStream.close()
            self.__disposed = True

    def flush(self) -> None:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        self._baseStream.flush()

    @property
    def flush_mode(self) -> FlushType:
        return self._baseStream._flushMode

    @flush_mode.setter
    def flush_mode(self, value: FlushType) -> None:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        self._baseStream._flushMode = value

    @property
    def length(self) -> int:
        raise NotImplementedException()

    @property
    def position(self) -> int:
        if self._baseStream._streamMode == zlibbasestream.ZlibBaseStream.StreamMode.Writer:
            return self._baseStream._z.total_bytes_out
        if self._baseStream._streamMode == zlibbasestream.ZlibBaseStream.StreamMode.Reader:
            return self._baseStream._z.total_bytes_in
        return 0

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        return self._baseStream.read(buffer, offset, count)

    def seek(self, offset: int, origin: int) -> int:
        raise NotImplementedException()

    def set_length(self, value: int) -> None:
        raise NotImplementedException()

    @property
    def strategy(self) -> CompressionStrategy:
        return self._baseStream.Strategy

    @strategy.setter
    def strategy(self, value: CompressionStrategy) -> None:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        self._baseStream.Strategy = value

    @property
    def total_in(self) -> int:
        return self._baseStream._z.total_bytes_in

    @property
    def total_out(self) -> int:
        return self._baseStream._z.total_bytes_out

    @staticmethod
    def uncompress_buffer(compressed: list[int]) -> list[int]:
        return zlibbasestream.ZlibBaseStream.uncompress_buffer(compressed, DeflateStream)

    @staticmethod
    def uncompress_string(compressed: list[int]) -> str:
        return zlibbasestream.ZlibBaseStream.uncompress_string(compressed, DeflateStream)

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        if self.__disposed:
            raise ObjectDisposedException("DeflateStream")
        self._baseStream.write(buffer, offset, count)