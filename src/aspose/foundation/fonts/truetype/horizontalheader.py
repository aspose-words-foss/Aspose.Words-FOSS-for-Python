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


class HorizontalHeader(TTTable):
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        super().__init__()
        self.Version: int = reader.read_u_int_32()
        # WORDSNET-Test27393 Version 2 is not defined in OTF spec but in this case there is legacy Taiwan font
        # with version 2 which is handled well by MW and Windows.
        if self.Version != 0x00010000 and self.Version != 0x00020000:
            raise NotSupportedException("Unsupported horizontal header version.")

        self.Ascender: int = reader.read_int_16()
        self.Descender: int = reader.read_int_16()
        self.LineGap: int = reader.read_int_16()
        self.AdvanceWidthMax: int = reader.read_u_int_16()

        self.MinLeftSideBearing: int = reader.read_int_16()
        self.MinRightSideBearing: int = reader.read_int_16()
        self.XMaxExtent: int = reader.read_int_16()

        self.CaretSlopeRise: int = reader.read_int_16()
        self.CaretSlopeRun: int = reader.read_int_16()
        self.CaretOffset: int = reader.read_int_16()

        self.r1: int = reader.read_int_16()
        self.r2: int = reader.read_int_16()
        self.r3: int = reader.read_int_16()
        self.r4: int = reader.read_int_16()

        self.MetricDataFormat: int = reader.read_int_16()
        self.NumberOfHMetrics: int = reader.read_u_int_16()

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_32(self.Version)

        writer.write_int_16(self.Ascender)
        writer.write_int_16(self.Descender)
        writer.write_int_16(self.LineGap)
        writer.write_int_16(self.AdvanceWidthMax)

        writer.write_int_16(self.MinLeftSideBearing)
        writer.write_int_16(self.MinRightSideBearing)
        writer.write_int_16(self.XMaxExtent)

        writer.write_int_16(self.CaretSlopeRise)
        writer.write_int_16(self.CaretSlopeRun)
        writer.write_int_16(self.CaretOffset)

        writer.write_int_16(self.r1)
        writer.write_int_16(self.r2)
        writer.write_int_16(self.r3)
        writer.write_int_16(self.r4)

        writer.write_int_16(self.MetricDataFormat)
        writer.write_int_16(self.NumberOfHMetrics)