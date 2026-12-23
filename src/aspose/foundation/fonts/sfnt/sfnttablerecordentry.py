from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


def _int32(value: int) -> int:
    # C# int arithmetic is unchecked: results wrap to 32 bits.
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _byte_at(data: list[int], index: int) -> int:
    # C# never counts a negative index from the end; an out-of-range array access throws.
    if 0 <= index < len(data):
        return data[index]
    raise IndexOutOfRangeException()


def _utf16_units(text: str) -> list[int]:
    # C# Length and indexing count UTF-16 code units; a character outside the BMP is two.
    encoded = text.encode("utf-16-le", "surrogatepass")
    return [encoded[i] | (encoded[i + 1] << 8) for i in range(0, len(encoded), 2)]


class SfntTableRecordEntry:
    StructureSize: int = 16

    def __init__(self) -> None:
        self.Tag: str = ""
        self.Checksum: int = 0
        self.Offset: int = 0
        self.Length: int = 0

    @overload
    @staticmethod
    def calculate_checksum(data: list[int], /) -> int: ...

    @overload
    @staticmethod
    def calculate_checksum(data: list[int], index: int, count: int, /) -> int: ...

    @staticmethod
    def calculate_checksum(data: list[int], index: int = ..., count: int = ..., /) -> int:
        if index is ... and count is ...:
            index, count = 0, len(data)
        elif index is ... or count is ...:
            raise TypeError("calculate_checksum takes data alone, or data with index and count")
        total = 0
        ptr = index
        # C# integer division truncates toward zero.
        whole_count = abs(count) // 4
        if count < 0:
            whole_count = -whole_count
        for _ in range(whole_count):
            v3 = _byte_at(data, ptr)
            v2 = _byte_at(data, ptr + 1)
            v1 = _byte_at(data, ptr + 2)
            v0 = _byte_at(data, ptr + 3)
            ptr += 4
            value = _int32(v0 | (v1 << 8) | (v2 << 16) | (v3 << 24))
            total = _int32(total + value)
        # As in the C#, the trailing bytes are tested against count, not against index + count.
        v3 = 0
        if ptr < count:
            v3 = _byte_at(data, ptr)
            ptr += 1
        v2 = 0
        if ptr < count:
            v2 = _byte_at(data, ptr)
            ptr += 1
        v1 = 0
        if ptr < count:
            v1 = _byte_at(data, ptr)
        v0 = 0
        last_value = _int32(v0 | (v1 << 8) | (v2 << 16) | (v3 << 24))
        total = _int32(total + last_value)
        return total

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> SfntTableRecordEntry:
        result = SfntTableRecordEntry()
        result.Tag = "".join(reader.read_byte_chars(4))
        result.Checksum = reader.read_int_32()
        result.Offset = reader.read_u_int_32()
        result.Length = reader.read_u_int_32()
        return result

    def write(self, writer: BigEndianBinaryWriter) -> None:
        for unit in _utf16_units(self.Tag):
            writer.write_byte(unit & 0xFF)
        writer.write_int_32(self.Checksum)
        writer.write_u_int_32(self.Offset)
        writer.write_u_int_32(self.Length)