from __future__ import annotations
from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class VerticalHeader(TTTable):
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        super().__init__()
        # WORDSNET-24139, WORDSNET-25217: customer fonts have an invalid 'vmtx' version value,
        # so the version is not validated.
        self.Version: int = reader.read_u_int_32()
        self.Ascender: int = reader.read_int_16()
        self.Descender: int = reader.read_int_16()
        self.LineGap: int = reader.read_int_16()
        self.AdvanceHeightMax: int = reader.read_u_int_16()

        self.MinTopSideBearing: int = reader.read_int_16()
        self.MinBottomSideBearing: int = reader.read_int_16()
        self.YMaxExtent: int = reader.read_int_16()

        self.CaretSlopeRise: int = reader.read_int_16()
        self.CaretSlopeRun: int = reader.read_int_16()
        self.CaretOffset: int = reader.read_int_16()

        # reserved
        self.r1: int = reader.read_int_16()
        self.r2: int = reader.read_int_16()
        self.r3: int = reader.read_int_16()
        self.r4: int = reader.read_int_16()

        self.MetricDataFormat: int = reader.read_int_16()
        self.NumberOfVMetrics: int = reader.read_u_int_16()

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_32(self.Version)

        writer.write_int_16(self.Ascender)
        writer.write_int_16(self.Descender)
        writer.write_int_16(self.LineGap)
        writer.write_int_16(self.AdvanceHeightMax)

        writer.write_int_16(self.MinTopSideBearing)
        writer.write_int_16(self.MinBottomSideBearing)
        writer.write_int_16(self.YMaxExtent)

        writer.write_int_16(self.CaretSlopeRise)
        writer.write_int_16(self.CaretSlopeRun)
        writer.write_int_16(self.CaretOffset)

        writer.write_int_16(self.r1)
        writer.write_int_16(self.r2)
        writer.write_int_16(self.r3)
        writer.write_int_16(self.r4)

        writer.write_int_16(self.MetricDataFormat)
        writer.write_int_16(self.NumberOfVMetrics)