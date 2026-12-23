from __future__ import annotations
from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import NotSupportedException
else:
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')


class MaximumProfile(TTTable):
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        super().__init__()
        self.Version: int = 0
        self.NumGlyphs: int = 0
        self.MaxPoints: int = 0
        self.MaxContours: int = 0
        self.MaxCompositePoints: int = 0
        self.MaxCompositeContours: int = 0
        self.MaxZones: int = 0
        self.MaxTwilightPoints: int = 0
        self.MaxStorage: int = 0
        self.MaxFunctionDefs: int = 0
        self.MaxInstructionDefs: int = 0
        self.MaxStackElements: int = 0
        self.MaxSizeOfInstructions: int = 0
        self.MaxComponentElements: int = 0
        self.MaxComponentDepth: int = 0

        self.Version = reader.read_u_int_32()
        self.NumGlyphs = reader.read_u_int_16()

        if self.Version == 0x00005000:
            return

        if self.Version != 0x00010000:
            raise NotSupportedException("Unsupported maximum profile version.")

        self.MaxPoints = reader.read_u_int_16()
        self.MaxContours = reader.read_u_int_16()
        self.MaxCompositePoints = reader.read_u_int_16()
        self.MaxCompositeContours = reader.read_u_int_16()

        self.MaxZones = reader.read_u_int_16()
        self.MaxTwilightPoints = reader.read_u_int_16()
        self.MaxStorage = reader.read_u_int_16()
        self.MaxFunctionDefs = reader.read_u_int_16()

        self.MaxInstructionDefs = reader.read_u_int_16()
        self.MaxStackElements = reader.read_u_int_16()
        self.MaxSizeOfInstructions = reader.read_u_int_16()
        self.MaxComponentElements = reader.read_u_int_16()
        self.MaxComponentDepth = reader.read_u_int_16()

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_32(self.Version)
        writer.write_int_16(self.NumGlyphs)

        if self.Version == 0x00005000:
            return

        writer.write_int_16(self.MaxPoints)
        writer.write_int_16(self.MaxContours)
        writer.write_int_16(self.MaxCompositePoints)
        writer.write_int_16(self.MaxCompositeContours)

        writer.write_int_16(self.MaxZones)
        writer.write_int_16(self.MaxTwilightPoints)
        writer.write_int_16(self.MaxStorage)
        writer.write_int_16(self.MaxFunctionDefs)

        writer.write_int_16(self.MaxInstructionDefs)
        writer.write_int_16(self.MaxStackElements)
        writer.write_int_16(self.MaxSizeOfInstructions)
        writer.write_int_16(self.MaxComponentElements)
        writer.write_int_16(self.MaxComponentDepth)