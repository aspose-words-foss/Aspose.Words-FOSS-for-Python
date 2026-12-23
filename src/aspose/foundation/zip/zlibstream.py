from __future__ import annotations
import typing
from typing import overload

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from dotnet.exceptions import NotImplementedException
    from dotnet.exceptions import ObjectDisposedException
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip import zlibconstants
    from aspose.foundation.zip.zlibbasestream import ZlibBaseStream
    from aspose.foundation.zip.zlibexception import ZlibException
    from aspose.foundation.zip.zlibstreamflavor import ZlibStreamFlavor
else:
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    zlibconstants = _lazy_import(globals(), 'zlibconstants', 'aspose.foundation.zip', 'zlibconstants')
    ZlibBaseStream = _lazy_import(globals(), 'ZlibBaseStream', 'aspose.foundation.zip.zlibbasestream', 'ZlibBaseStream')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')
    ZlibStreamFlavor = _lazy_import(globals(), 'ZlibStreamFlavor', 'aspose.foundation.zip.zlibstreamflavor', 'ZlibStreamFlavor')


class ZlibStream(Stream):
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
        # The (stream, mode, leaveOpen) overload passes its bool in the level place.
        if isinstance(level, bool):
            leaveOpen, level = level, CompressionLevel.Default
        if level is ...:
            level = CompressionLevel.Default
        if leaveOpen is ...:
            leaveOpen = False
        self._baseStream: ZlibBaseStream = ZlibBaseStream(stream, mode, level, ZlibStreamFlavor.ZLIB, leaveOpen)

    @property
    def buffer_size(self) -> int:
        return self._baseStream._bufferSize

    @buffer_size.setter
    def buffer_size(self, value: int) -> None:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        if self._baseStream._workingBuffer is not None:
            raise ZlibException("The working buffer is already set.")
        if value < zlibconstants.WorkingBufferSizeMin:
            raise ZlibException(f"Don't be silly. {value} bytes?? Use a bigger buffer.")
        self._baseStream._bufferSize = value

    @property
    def can_read(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        return self._baseStream._stream.readable()

    @property
    def can_seek(self) -> bool:
        return False

    @property
    def can_write(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        return self._baseStream._stream.writable()

    @staticmethod
    def compress_buffer(b: list[int]) -> list[int]:
        return ZlibBaseStream.compress_buffer(b, ZlibStream)

    @staticmethod
    def compress_string(s: str) -> list[int]:
        return ZlibBaseStream.compress_string(s, ZlibStream)

    def dispose(self, disposing: bool) -> None:
        super().dispose(disposing)
        if not self.__disposed:
            if disposing and self._baseStream is not None:
                self._baseStream.close()
            self.__disposed = True

    def flush(self) -> None:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        self._baseStream.flush()

    @property
    def flush_mode(self) -> FlushType:
        return self._baseStream._flushMode

    @flush_mode.setter
    def flush_mode(self, value: FlushType) -> None:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        self._baseStream._flushMode = value

    @property
    def length(self) -> int:
        raise NotImplementedException()

    @property
    def position(self) -> int:
        if self._baseStream._streamMode == ZlibBaseStream.StreamMode.Writer:
            return self._baseStream._z.total_bytes_out
        if self._baseStream._streamMode == ZlibBaseStream.StreamMode.Reader:
            return self._baseStream._z.total_bytes_in
        return 0

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        return self._baseStream.read(buffer, offset, count)

    def seek(self, offset: int, origin: int) -> int:
        raise NotImplementedException()

    def set_length(self, value: int) -> None:
        raise NotImplementedException()

    @property
    def total_in(self) -> int:
        return self._baseStream._z.total_bytes_in

    @property
    def total_out(self) -> int:
        return self._baseStream._z.total_bytes_out

    @staticmethod
    def uncompress_buffer(compressed: list[int]) -> list[int]:
        return ZlibBaseStream.uncompress_buffer(compressed, ZlibStream)

    @staticmethod
    def uncompress_string(compressed: list[int]) -> str:
        return ZlibBaseStream.uncompress_string(compressed, ZlibStream)

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        if self.__disposed:
            raise ObjectDisposedException("ZlibStream")
        self._baseStream.write(buffer, offset, count)