from __future__ import annotations
import datetime
import typing
from typing import overload

from dotnet.encoding import Encoding, Stream
from aspose.foundation.zip.zlibconstants import WorkingBufferSizeMin
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotImplementedException
    from dotnet.exceptions import ObjectDisposedException
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.zlibexception import ZlibException
    from aspose.foundation.zip.zlibstreamflavor import ZlibStreamFlavor
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')
    ZlibStreamFlavor = _lazy_import(globals(), 'ZlibStreamFlavor', 'aspose.foundation.zip.zlibstreamflavor', 'ZlibStreamFlavor')


class GZipStream(Stream):
    _unixEpoch: datetime.datetime = datetime.datetime(1970, 1, 1, 0, 0, 0)
    iso8859dash1: Encoding = Encoding.get_encoding("iso-8859-1")

    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, leaveOpen: bool, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel, leaveOpen: bool, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], mode: CompressionMode, level: CompressionLevel | bool = ..., leaveOpen: bool = ..., /) -> None:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        self.__last_modified = datetime.datetime.min
        self.__header_byte_count = 0
        self.__disposed = False
        self.__first_read_done = False
        self.__file_name = None
        self.__comment = None
        self.__crc_32 = 0
        if isinstance(level, bool):
            leaveOpen = level
            level = ...
        if level is ...:
            level = CompressionLevel.Default
        if leaveOpen is ...:
            leaveOpen = False
        self._baseStream: "ZlibBaseStream" = ZlibBaseStream(
            stream, mode, level, ZlibStreamFlavor.GZIP, leaveOpen
        )

    @property
    def buffer_size(self) -> int:
        return self._baseStream._bufferSize

    @buffer_size.setter
    def buffer_size(self, value: int) -> None:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        if self._baseStream._workingBuffer is not None:
            raise ZlibException("The working buffer is already set.")
        if value < WorkingBufferSizeMin:
            raise ZlibException(
                f"Don't be silly. {value} bytes?? Use a bigger buffer."
            )
        self._baseStream._bufferSize = value

    @property
    def can_read(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        return self._baseStream._stream.readable()

    @property
    def can_seek(self) -> bool:
        return False

    @property
    def can_write(self) -> bool:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        return self._baseStream._stream.writable()

    @property
    def comment(self) -> str:
        return self.__comment

    @comment.setter
    def comment(self, value: str) -> None:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        self.__comment = value

    @staticmethod
    def compress_buffer(b: list[int]) -> list[int]:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        return ZlibBaseStream.compress_buffer(b, GZipStream)

    @staticmethod
    def compress_string(s: str) -> list[int]:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        return ZlibBaseStream.compress_string(s, GZipStream)

    @property
    def crc_32(self) -> int:
        return self.__crc_32

    def dispose(self, disposing: bool) -> None:
        super().dispose(disposing)
        if not self.__disposed:
            if disposing and (self._baseStream is not None):
                self._baseStream.close()
                self.__crc_32 = self._baseStream.crc_32
            self.__disposed = True

    def emit_header(self) -> int:
        comment_bytes = None
        filename_bytes = None
        cb_length = 0
        fn_length = 0

        if self.comment is not None:
            comment_bytes = GZipStream.iso8859dash1.get_bytes(self.comment)
            cb_length = len(comment_bytes) + 1

        if self.file_name is not None:
            filename_bytes = GZipStream.iso8859dash1.get_bytes(self.file_name)
            fn_length = len(filename_bytes) + 1

        buffer_length = 10 + cb_length + fn_length
        header = [0] * buffer_length
        i = 0

        # ID
        header[i] = 0x1F
        i += 1
        header[i] = 0x8B
        i += 1

        # compression method
        header[i] = 8
        i += 1
        flag = 0
        if self.comment is not None:
            flag ^= 0x10
        if self.file_name is not None:
            flag ^= 0x8

        # flag
        header[i] = flag
        i += 1

        # mtime
        if self.__last_modified == datetime.datetime.min:
            self.__last_modified = datetime.datetime.now()
        delta = self.__last_modified - GZipStream._unixEpoch
        timet = int(delta.total_seconds())
        header[i:i + 4] = list((timet & 0xFFFFFFFF).to_bytes(4, "little"))
        i += 4

        # xflg
        header[i] = 0
        i += 1
        # OS
        header[i] = 0xFF
        i += 1

        # filename
        if fn_length > 0 and filename_bytes is not None:
            header[i:i + fn_length - 1] = filename_bytes[0:fn_length - 1]
            i += fn_length - 1
            header[i] = 0
            i += 1

        # comment
        if cb_length > 0 and comment_bytes is not None:
            header[i:i + cb_length - 1] = comment_bytes[0:cb_length - 1]
            i += cb_length - 1
            header[i] = 0

        streams.write(self._baseStream._stream, header, 0, len(header))

        return len(header)

    @property
    def file_name(self) -> str:
        return self.__file_name

    @file_name.setter
    def file_name(self, value: str) -> None:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        self.__file_name = value
        if self.__file_name is None:
            return
        if "/" in self.__file_name:
            self.__file_name = self.__file_name.replace("/", "\\")
        if self.__file_name.endswith("\\"):
            raise InvalidOperationException("Illegal filename")
        if "\\" in self.__file_name:
            # trim any leading path
            self.__file_name = self.__file_name.rsplit("/", 1)[-1]

    def flush(self) -> None:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        self._baseStream.flush()

    @property
    def flush_mode(self) -> FlushType:
        return self._baseStream._flushMode

    @flush_mode.setter
    def flush_mode(self, value: FlushType) -> None:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        self._baseStream._flushMode = value

    @property
    def last_modified(self) -> datetime.datetime:
        return self.__last_modified

    @property
    def length(self) -> int:
        raise NotImplementedException()

    @property
    def position(self) -> int:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        if self._baseStream._streamMode == ZlibBaseStream.StreamMode.Writer:
            return self._baseStream._z.total_bytes_out + self.__header_byte_count
        if self._baseStream._streamMode == ZlibBaseStream.StreamMode.Reader:
            return self._baseStream._z.total_bytes_in + self._baseStream._gzipHeaderByteCount
        return 0

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        n = self._baseStream.read(buffer, offset, count)

        if not self.__first_read_done:
            self.__first_read_done = True
            self.file_name = self._baseStream._GzipFileName
            self.comment = self._baseStream._GzipComment
        return n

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
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        return ZlibBaseStream.uncompress_buffer(compressed, GZipStream)

    @staticmethod
    def uncompress_string(compressed: list[int]) -> str:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        return ZlibBaseStream.uncompress_string(compressed, GZipStream)

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        from aspose.foundation.zip.zlibbasestream import ZlibBaseStream

        if self.__disposed:
            raise ObjectDisposedException("GZipStream")
        if self._baseStream._streamMode == ZlibBaseStream.StreamMode.Undefined:
            if self._baseStream.want_compress:
                # first write in compression, therefore, emit the GZIP header
                self.__header_byte_count = self.emit_header()
            else:
                raise InvalidOperationException()

        self._baseStream.write(buffer, offset, count)