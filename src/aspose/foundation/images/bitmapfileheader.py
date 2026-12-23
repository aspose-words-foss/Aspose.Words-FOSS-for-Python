from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter


class BitmapFileHeader:
    StructureSize: int = 14

    def __init__(self) -> None:
        self.FileType: int = 0x4D42  # BM
        self.Size: int = 0
        self.Reserved1: int = 0
        self.Reserved2: int = 0
        self.OffBits: int = 0

    def read(self, reader: BinaryReader) -> None:
        self.FileType = reader.read_u_int_16()
        self.Size = reader.read_u_int_32()
        self.Reserved1 = reader.read_u_int_16()
        self.Reserved2 = reader.read_u_int_16()
        self.OffBits = reader.read_u_int_32()

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_16(((self.FileType + 0x8000) & 0xFFFF) - 0x8000)
        writer.write_int_32(((self.Size + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        writer.write_int_16(((self.Reserved1 + 0x8000) & 0xFFFF) - 0x8000)
        writer.write_int_16(((self.Reserved2 + 0x8000) & 0xFFFF) - 0x8000)
        writer.write_int_32(((self.OffBits + 0x80000000) & 0xFFFFFFFF) - 0x80000000)