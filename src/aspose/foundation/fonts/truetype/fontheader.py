from __future__ import annotations

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
else:
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')


class FontHeader(TTTable):
    def __init__(self) -> None:
        super().__init__()
        self.Version: int = 0
        self.Revision: int = 0
        self.CheckSumAdjustment: int = 0
        self.MagicNumber: int = 0
        self.Flags: int = 0
        self.UnitsPerEm: int = 0
        self.CreatedTime: int = 0
        self.ModifiedTime: int = 0
        self.XMin: int = 0
        self.YMin: int = 0
        self.XMax: int = 0
        self.YMax: int = 0
        self.MacStyle: int = 0
        self.LowestRecPpem: int = 0
        self.FontDirectionHint: int = 0
        self.IndexToLocFormat: int = 0
        self.GlyphDataFormat: int = 0

    @property
    def is_loca_short(self) -> bool:
        return self.IndexToLocFormat == 0

    @is_loca_short.setter
    def is_loca_short(self, value: bool) -> None:
        self.IndexToLocFormat = 0 if value else 1

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> FontHeader:
        header = FontHeader()

        header.Version = reader.read_u_int_32()
        # WORDSNET-Test27393 Version 2 is not defined in OTF spec but in this case there is legacy Taiwan font
        # with version 2 which is handled well by MW and Windows.
        if header.Version != 0x00010000 and header.Version != 0x00020000:
            raise NotSupportedException("Unsupported font head version.")
        header.Revision = reader.read_u_int_32()
        header.CheckSumAdjustment = reader.read_u_int_32()
        header.MagicNumber = reader.read_u_int_32()
        if header.MagicNumber != 0x5F0F3CF5:
            raise NotSupportedException("Unsupported font head magic number.")
        header.Flags = reader.read_u_int_16()
        header.UnitsPerEm = reader.read_u_int_16()
        header.CreatedTime = reader.read_int_64()
        header.ModifiedTime = reader.read_int_64()
        header.XMin = reader.read_int_16()
        header.YMin = reader.read_int_16()
        header.XMax = reader.read_int_16()
        header.YMax = reader.read_int_16()
        header.MacStyle = reader.read_u_int_16()
        header.LowestRecPpem = reader.read_u_int_16()
        header.FontDirectionHint = reader.read_int_16()
        header.IndexToLocFormat = reader.read_int_16()
        header.GlyphDataFormat = reader.read_int_16()

        return header

    @property
    def style(self) -> FontStyle:
        style = FontStyle(0)
        if (self.MacStyle & 0x01) != 0:
            style |= FontStyle.Bold
        if (self.MacStyle & 0x02) != 0:
            style |= FontStyle.Italic
        if (self.MacStyle & 0x04) != 0:
            style |= FontStyle.Underline
        return style

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_32(self.Version)
        writer.write_u_int_32(self.Revision)
        writer.write_u_int_32(self.CheckSumAdjustment)
        writer.write_u_int_32(self.MagicNumber)
        writer.write_u_int_16(self.Flags)
        writer.write_u_int_16(self.UnitsPerEm)
        writer.write_int_64(self.CreatedTime)
        writer.write_int_64(self.ModifiedTime)
        writer.write_int_16(self.XMin)
        writer.write_int_16(self.YMin)
        writer.write_int_16(self.XMax)
        writer.write_int_16(self.YMax)
        writer.write_u_int_16(self.MacStyle)
        writer.write_u_int_16(self.LowestRecPpem)
        writer.write_int_16(self.FontDirectionHint)
        writer.write_int_16(self.IndexToLocFormat)
        writer.write_int_16(self.GlyphDataFormat)