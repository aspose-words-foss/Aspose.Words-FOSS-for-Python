from __future__ import annotations
import typing

import zlib
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.zip.zlibexception import ZlibException
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')


class CRC32:
    __BUFFER_SIZE: int = 8192
    __crc_32_table: list[int]

    def __init__(self) -> None:
        self.__total_bytes_read: int = 0
        self.__running_crc_32_result: int = 0xFFFFFFFF

    @classmethod
    def _static_init(cls) -> None:
        # This is the official polynomial used by CRC32 in PKZip.
        # Often the polynomial is shown reversed as 0x04C11DB7.
        dw_polynomial = 0xEDB88320
        table = [0] * 256
        for i in range(256):
            dw_crc = i
            for _ in range(8):
                if (dw_crc & 1) == 1:
                    dw_crc = (dw_crc >> 1) ^ dw_polynomial
                else:
                    dw_crc >>= 1
            table[i] = dw_crc
        cls.__crc_32_table = table

    @staticmethod
    def compute_crc_32(W: int, B: int) -> int:
        return CRC32.internal_compute_crc_32(W & 0xFFFFFFFF, B)

    @property
    def crc_32_result(self) -> int:
        # return one's complement of the running result
        value = (~self.__running_crc_32_result) & 0xFFFFFFFF
        return value - 0x100000000 if value >= 0x80000000 else value

    def get_crc_32(self, input: typing.IO[bytes]) -> int:
        return self.get_crc_32_and_copy(input, None)

    def get_crc_32_and_copy(self, input: typing.IO[bytes], output: typing.IO[bytes]) -> int:
        if input is None:
            raise ZlibException("The input stream must not be null.")
        # UInt32 crc32Result.
        # crc32Result = 0xFFFFFFFF.
        buffer: list[int] = [0] * CRC32.__BUFFER_SIZE
        read_size: int = CRC32.__BUFFER_SIZE
        self.__total_bytes_read = 0
        count = streams.read(input, buffer, 0, read_size)
        if output is not None:
            streams.write(output, buffer, 0, count)
        self.__total_bytes_read += count
        while count > 0:
            self.slurp_block(buffer, 0, count)
            count = streams.read(input, buffer, 0, read_size)
            if output is not None:
                streams.write(output, buffer, 0, count)
            self.__total_bytes_read += count
        value = (~self.__running_crc_32_result) & 0xFFFFFFFF
        return value - 0x100000000 if value >= 0x80000000 else value

    def slurp_block(self, block: list[int], offset: int, count: int) -> None:
        if block is None:
            raise ZlibException("The data buffer must not be null.")
        if count > 0:
            if offset < 0 or offset + count > len(block):
                raise IndexOutOfRangeException()
            try:
                data = bytes(block[offset:offset + count])
            except ValueError:
                raise IndexOutOfRangeException()
            crc = zlib.crc32(data, (~self.__running_crc_32_result) & 0xFFFFFFFF)
            self.__running_crc_32_result = (~crc) & 0xFFFFFFFF
        self.__total_bytes_read += count

    @property
    def total_bytes_read(self) -> int:
        return self.__total_bytes_read

    @staticmethod
    def internal_compute_crc_32(W: int, B: int) -> int:
        W = W & 0xFFFFFFFF
        value = CRC32.__crc_32_table[(W ^ B) & 0xFF] ^ (W >> 8)
        return value - 0x100000000 if value >= 0x80000000 else value


CRC32._static_init()