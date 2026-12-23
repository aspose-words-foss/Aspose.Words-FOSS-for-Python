from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.ss import sector
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')


class Header:
    MaxDifatEntriesInHeader: int = 109
    DifatInHeaderOffset: int = 0x4C
    __supported_major_version: int = 3
    # unchecked((long)0xe11ab1a1e011cfd0): the same bits, read as a signed long
    __signature: int = 0xE11AB1A1E011CFD0 - (1 << 64)
    __clsid_length: int = 16

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, reader: BinaryReader = ..., /) -> None:
        self.MinorVersion: int = 0
        self.MajorVersion: int = 0
        self.SectorShift: int = 0
        self.MiniSectorShift: int = 0
        self.CsectDir: int = 0
        self.CsectFat: int = 0
        self.SectDirStart: int = 0
        self.MiniSectorCutoff: int = 0
        self.SectMiniFatStart: int = 0
        self.CsectMiniFat: int = 0
        self.SectDifStart: int = 0
        self.CsectDif: int = 0
        if reader is ...:
            self.MinorVersion = 33
            self.MajorVersion = Header.__supported_major_version
            self.SectorShift = 9
            self.MiniSectorShift = 6
            self.MiniSectorCutoff = 4096
            return
        sig = reader.read_int_64()
        if sig != Header.__signature:
            raise InvalidOperationException("This is not a structured storage file.")
        reader.read_bytes(Header.__clsid_length)
        self.MinorVersion = reader.read_u_int_16()
        self.MajorVersion = reader.read_u_int_16()
        if self.MajorVersion > Header.__supported_major_version:
            raise NotSupportedException("This structured storage version is not supported.")
        reader.read_u_int_16()
        self.SectorShift = reader.read_u_int_16()
        self.MiniSectorShift = reader.read_u_int_16()
        reader.read_u_int_16()
        reader.read_u_int_32()
        self.CsectDir = reader.read_int_32()
        self.CsectFat = reader.read_int_32()
        self.SectDirStart = reader.read_u_int_32()
        reader.read_u_int_32()
        self.MiniSectorCutoff = reader.read_u_int_32()
        self.SectMiniFatStart = reader.read_u_int_32()
        self.CsectMiniFat = reader.read_int_32()
        self.SectDifStart = reader.read_u_int_32()
        self.CsectDif = reader.read_int_32()

    def is_big_enough_for_fat(self, streamLength: int) -> bool:
        return streamLength >= self.MiniSectorCutoff

    @property
    def mini_fat_length(self) -> int:
        return self.CsectMiniFat * sector.SectorSize

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_64(Header.__signature)
        writer.write_bytes([0] * Header.__clsid_length)
        writer.write_u_int_16(self.MinorVersion)
        writer.write_u_int_16(self.MajorVersion)
        writer.write_u_int_16(0xFFFE)
        writer.write_u_int_16(self.SectorShift)
        writer.write_u_int_16(self.MiniSectorShift)
        writer.write_int_16(0)
        writer.write_int_32(0)
        writer.write_int_32(self.CsectDir)
        writer.write_int_32(self.CsectFat)
        writer.write_u_int_32(self.SectDirStart)
        writer.write_int_32(0)
        writer.write_u_int_32(self.MiniSectorCutoff)
        writer.write_u_int_32(self.SectMiniFatStart)
        writer.write_int_32(self.CsectMiniFat)
        writer.write_u_int_32(self.SectDifStart)
        writer.write_int_32(self.CsectDif)