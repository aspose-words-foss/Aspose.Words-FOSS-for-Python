from __future__ import annotations

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.truetype.hdmxdevicerecord import HdmxDeviceRecord
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HdmxDeviceRecord = _lazy_import(globals(), 'HdmxDeviceRecord', 'aspose.foundation.fonts.truetype.hdmxdevicerecord', 'HdmxDeviceRecord')


class HdmxTable(TTTable):
    def __init__(self) -> None:
        super().__init__()
        self.NumGlyphs: int = 0
        self.Version: int = 0
        self.DeviceRecordSize: int = 0
        # null in C# until Read or a caller sets it
        self.DeviceRecords: list[HdmxDeviceRecord] = None

    @staticmethod
    def read(reader: BigEndianBinaryReader, numGlyphs: int) -> HdmxTable:
        hdmx = HdmxTable()

        hdmx.NumGlyphs = numGlyphs
        hdmx.Version = reader.read_u_int_16()
        num_records = reader.read_int_16()
        hdmx.DeviceRecordSize = reader.read_int_32()

        if num_records < 0 or hdmx.DeviceRecordSize < HdmxDeviceRecord.get_actual_record_size(numGlyphs):
            raise InvalidOperationException("Unsupported hdmx table format.")

        hdmx.DeviceRecords = [None] * num_records
        for i in range(num_records):
            hdmx.DeviceRecords[i] = HdmxDeviceRecord.read(reader, numGlyphs, hdmx.DeviceRecordSize)

        return hdmx

    def set_optimal_record_size(self) -> None:
        # Spec says that records should be long aligned so increase actualRecordSize to multiply 4.
        self.DeviceRecordSize = mathutil.round_up(HdmxDeviceRecord.get_actual_record_size(self.NumGlyphs), 4)

    def write(self, writer: BigEndianBinaryWriter) -> None:
        self.write_header(writer)

        for record in self.DeviceRecords:
            record.write(writer, self.DeviceRecordSize)

    def write_header(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(self.Version)
        writer.write_int_16(len(self.DeviceRecords))
        writer.write_int_32(self.DeviceRecordSize)