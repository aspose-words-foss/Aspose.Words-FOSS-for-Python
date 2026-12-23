from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class CtfHdmxDeviceRecord:
    def __init__(self) -> None:
        self.PixelSize: int = 0
        self.MaxWidth: int = 0

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> CtfHdmxDeviceRecord:
        record = CtfHdmxDeviceRecord()
        record.PixelSize = reader.read_byte()
        record.MaxWidth = reader.read_byte()
        return record

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_byte(self.PixelSize)
        writer.write_byte(self.MaxWidth)