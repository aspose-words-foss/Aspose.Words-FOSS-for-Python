from __future__ import annotations
import os
import typing

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.ss import fatentrytype
    from aspose.foundation.ss import sector
    from dotnet.encoding import BinaryReader
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.ss.sectcollection import SectCollection
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    fatentrytype = _lazy_import(globals(), 'fatentrytype', 'aspose.foundation.ss', 'fatentrytype')
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


def _to_int32(value: int) -> int:
    # The (int) cast of a long keeps the low 32 bits.
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _div_int32(a: int, b: int) -> int:
    # C# integer division truncates toward zero.
    quotient = abs(a) // abs(b)
    return quotient if (a >= 0) == (b >= 0) else -quotient


def _rem_int32(a: int, b: int) -> int:
    # C# % takes the sign of the dividend.
    remainder = abs(a) % abs(b)
    return remainder if a >= 0 else -remainder


class CompoundStream(Stream):
    __cache_size: int = 10

    def __init__(self, srcStream: typing.IO[bytes], fat: SectCollection, sectStart: int, length: int, sectorSize: int) -> None:
        super().__init__()
        self.__fat: SectCollection = fat
        self.__length: int = length
        self.__sect_start: int = sectStart
        self.__src_stream: typing.IO[bytes] = srcStream
        self.__sector_size: int = sectorSize

        self.__position: int = 0
        self.__cached_sect_bytes: dict[int, list[int]] = {}
        self.__last_sect_index: int = -2147483648
        self.__last_sect: int = 0

    def cache_sect(self, sectStart: int, sect: int) -> list[int]:
        reader = BinaryReader(self.__src_stream)
        self.__src_stream.seek(sector.sector_to_offset(sect, self.__sector_size))
        sect_bytes = reader.read_bytes(self.__sector_size)

        # Remove some entry.
        if len(self.__cached_sect_bytes) > self.__cache_size:
            for key in list(self.__cached_sect_bytes):
                del self.__cached_sect_bytes[key]
                break

        self.__cached_sect_bytes[sectStart] = sect_bytes
        return sect_bytes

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
        raise NotImplementedException("Close()")

    def flush(self) -> None:
        # Read-only for a while.
        raise NotImplementedException()

    def get_sect_bytes(self) -> list[int]:
        # Starting sector for this position.
        section_index = _div_int32(_to_int32(self.__position), self.__sector_size)
        sector_start = section_index * self.__sector_size

        # Try to get cached bytes.
        sect_bytes = dictionaryextension.get_value_or_null(self.__cached_sect_bytes, sector_start)
        if sect_bytes is not None:
            # Cache hit.
            return sect_bytes

        # Cache miss.
        if (section_index - 1) == self.__last_sect_index:
            # We have cached sect from previous search so use it.
            sect = self.__fat[self.__last_sect]
        else:
            # Otherwise perform full FAT search.
            sect = self.__sect_start
            for _ in range(section_index):
                if self.is_end_sect(sect):
                    raise InvalidOperationException("Unable to read beyound stream.")
                sect = self.__fat[sect]

        self.__last_sect_index = section_index
        self.__last_sect = sect

        sect_bytes = self.cache_sect(sector_start, sect)
        return sect_bytes

    @staticmethod
    def is_end_sect(sect: int) -> bool:
        return (sect == fatentrytype.EndOfChain) or (sect == fatentrytype.FreeSect)

    @property
    def length(self) -> int:
        return self.__length

    @property
    def position(self) -> int:
        return self.__position

    @position.setter
    def position(self, value: int) -> None:
        self.__position = value

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        bytes_to_read = min(count, _to_int32(self.__length - self.__position))
        bytes_to_read = max(bytes_to_read, 0)
        actual_read = 0

        dst_offset = offset
        while bytes_to_read > actual_read:
            sect_bytes = self.get_sect_bytes()

            local_pos = _rem_int32(_to_int32(self.__position), self.__sector_size)
            local_bytes_to_read = min(self.__sector_size - local_pos, count - actual_read)

            # Array.Copy(sectBytes, localPos, buffer, dstOffset, localBytesToRead)
            for k in range(local_bytes_to_read):
                buffer[dst_offset + k] = sect_bytes[local_pos + k]

            self.__position += local_bytes_to_read
            actual_read += local_bytes_to_read
            dst_offset += local_bytes_to_read

        return actual_read

    def read_byte(self) -> int:
        one_byte_array = [0]
        r = self.read(one_byte_array, 0, 1)
        if r == 0:
            return -1
        return one_byte_array[0]

    def seek(self, offset: int, origin: int) -> int:
        if origin == os.SEEK_SET:
            self.__position = offset
        elif origin == os.SEEK_CUR:
            self.__position += offset
        elif origin == os.SEEK_END:
            self.__position = self.__length - offset
        else:
            pass

        return self.__position

    def set_length(self, value: int) -> None:
        # Read-only for a while.
        raise NotImplementedException()

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        # Read-only for a while.
        raise NotImplementedException()

    def write_byte(self, value: int) -> None:
        # Read-only for a while.
        raise NotImplementedException("WriteByte(byte value)")