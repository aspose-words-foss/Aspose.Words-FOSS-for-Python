from __future__ import annotations
import builtins
import os
import typing

from dotnet.encoding import MemoryStream
from aspose.foundation import _fast_paths
from aspose.foundation import _fast_io
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.crccalculatorstream import CrcCalculatorStream
    from aspose.foundation.zip.deflatestream import DeflateStream
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import EndOfStreamException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.common.zipexception import ZipException
else:
    CompressionMode = _lazy_import(globals(), 'CompressionMode', 'aspose.foundation.zip.compressionmode', 'CompressionMode')
    CrcCalculatorStream = _lazy_import(globals(), 'CrcCalculatorStream', 'aspose.foundation.zip.crccalculatorstream', 'CrcCalculatorStream')
    DeflateStream = _lazy_import(globals(), 'DeflateStream', 'aspose.foundation.zip.deflatestream', 'DeflateStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    EndOfStreamException = _lazy_import(globals(), 'EndOfStreamException', 'dotnet.exceptions', 'EndOfStreamException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')


def _cs_mod(a: int, b: int) -> int:
    # C# integer '%': the result takes the sign of the dividend.
    r = abs(a) % abs(b)
    return -r if a < 0 else r


class ZipStream(MemoryStream):

    def __init__(self, compressedData: MemoryStream, length: int, isCompressed: bool) -> None:
        super().__init__()
        self.__position: int = 0
        self.__buffer_position: int = 0
        self.__chunk_size: int = 0
        self.__buffer: list[int] = None
        self.__decompressed_stream: typing.IO[bytes] = None
        try:
            self.__length: int = length
            self.__is_compressed: bool = isCompressed

            # WORDSNET-13730 Reduce buffer size to avoid the impossibility to allocate memory for the buffer.
            # This problem may occur when memory is fragmented.
            default_buffer_size = 1 << 17  # 128 Kb.
            optimized_buffer_size = 1 << 15  # 32 Kb.
            data_boundary_size = 600 * 1024  # 600 Kb.
            max_buffer_size = default_buffer_size if length > data_boundary_size else optimized_buffer_size

            self.__buffer_size: int = int(min(self.__length, max_buffer_size))
            self.__compressed_stream: typing.IO[bytes] = compressedData

            self.initialize_buffer()
        except builtins.Exception as ex1:
            if not isinstance(ex1, ZipException):
                # wrap the original exception and throw
                raise ZipException("Cannot extract", ex1) from ex1
            raise

    @property
    def can_read(self) -> bool:
        return True

    @property
    def can_seek(self) -> bool:
        return True

    @property
    def can_write(self) -> bool:
        return False

    def close(self) -> None:
        self.__compressed_stream.close()
        self.__decompressed_stream.close()

    def dispose(self, disposing: bool) -> None:
        self.__compressed_stream.close()
        self.__decompressed_stream.close()

        super().dispose(disposing)

    def get_buffer(self) -> list[int]:
        return self.to_array()

    def initialize_buffer(self) -> None:
        if _fast_paths.ENABLED:
            if _fast_io.initialize_zip_buffer(self) is not _fast_paths.DECLINED:
                return
        self._initialize_buffer_port()

    def _initialize_buffer_port(self) -> None:
        self.__position = 0
        self.__buffer_position = 0
        self.__compressed_stream.seek(0)
        if self.__buffer is None:
            self.__buffer = [0] * self.__buffer_size

        deflate_stream = (
            DeflateStream(self.__compressed_stream, CompressionMode.Decompress, True)
            if self.__is_compressed
            else self.__compressed_stream
        )

        self.__decompressed_stream = CrcCalculatorStream(deflate_stream)

        self.__chunk_size = streams.read(self.__decompressed_stream, self.__buffer, 0, self.__buffer_size)

    @property
    def length(self) -> int:
        return self.__length

    @property
    def position(self) -> int:
        return self.__position

    @position.setter
    def position(self, value: int) -> None:
        self.set_position(value)

    def position_is_in_chunk(self, value: int) -> bool:
        return self.__buffer_position <= value < self.__buffer_position + self.__chunk_size

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        if self.__chunk_size == 0:
            return 0

        bytes_to_read = count
        actual_read = 0

        dst_offset = offset

        while bytes_to_read > actual_read:
            local_pos = _cs_mod(self.__position, self.__buffer_size)
            local_bytes_to_read = min(self.__chunk_size - local_pos, count - actual_read)

            buffer[dst_offset:dst_offset + local_bytes_to_read] = \
                self.__buffer[local_pos:local_pos + local_bytes_to_read]

            self.__position += local_bytes_to_read
            actual_read += local_bytes_to_read
            dst_offset += local_bytes_to_read

            if not self.position_is_in_chunk(self.__position):
                self.read_next_chunk()

            if self.__chunk_size == 0:
                return actual_read

        return actual_read

    def read_byte(self) -> int:
        if self.__chunk_size == 0:
            return -1

        result = self.__buffer[_cs_mod(self.__position, self.__buffer_size)]
        self.__position += 1
        if not self.position_is_in_chunk(self.__position):
            self.read_next_chunk()

        return result

    def read_large_data(self, allData: list[int], length: int) -> None:
        actual_read = 0
        buffer = [0] * self.__buffer_size

        chunk_size = self.read(buffer, 0, self.__buffer_size)

        while actual_read < length and chunk_size > 0:
            allData[actual_read:actual_read + chunk_size] = buffer[0:chunk_size]

            chunk_size = self.read(buffer, 0, self.__buffer_size)
            actual_read += chunk_size

    def read_next_chunk(self) -> int:
        if _fast_paths.ENABLED:
            result = _fast_io.read_next_zip_chunk(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_next_chunk_port()

    def _read_next_chunk_port(self) -> int:
        bytes_read = streams.read(self.__decompressed_stream, self.__buffer, 0, self.__buffer_size)
        self.__buffer_position += self.__chunk_size
        self.__chunk_size = bytes_read
        return bytes_read

    def seek(self, offset: int, origin: int) -> int:
        if origin == os.SEEK_SET:
            self.set_position(offset)
        elif origin == os.SEEK_CUR:
            self.set_position(self.__position + offset)
        elif origin == os.SEEK_END:
            self.set_position(self.__length - offset)
        else:
            pass

        return self.__position

    def set_length(self, value: int) -> None:
        raise NotImplementedException(" Zip Stream SetLength")

    def set_position(self, value: int) -> None:
        if self.position_is_in_chunk(value):
            self.__position = value
        else:
            if value < 0:
                raise ArgumentOutOfRangeException("Negative ZipStream position.")

            if value < self.__buffer_position:
                self.initialize_buffer()

            while not self.position_is_in_chunk(value) and self.__chunk_size > 0:
                self.read_next_chunk()

            self.__position = value

    def to_array(self) -> list[int]:
        old_position = self.__position

        self.set_position(0)
        all_data = [0] * self.__length

        if self.__length > 2147483647:
            self.read_large_data(all_data, self.__length)
        else:
            bytes_read = 0
            total_bytes_read = 0
            to_read = int(self.__length)

            # Keep reading until we've read all requested bytes or can't read any more
            while total_bytes_read < to_read:
                bytes_read = self.read(all_data, total_bytes_read, to_read - total_bytes_read)
                if bytes_read <= 0:
                    break
                total_bytes_read += bytes_read

            if total_bytes_read < to_read:
                raise EndOfStreamException(
                    f"Requested {to_read} bytes but could only read {total_bytes_read}"
                )

        self.set_position(old_position)
        return all_data

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        raise NotImplementedException(" Zip Stream Write")

    def write_byte(self, value: int) -> None:
        raise NotImplementedException(" Zip Stream WriteByte")

    def write_to(self, stream: typing.IO[bytes]) -> None:
        raise NotImplementedException(" Zip Stream WriteTo")