from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class HdmxDeviceRecord:
    def __init__(self) -> None:
        self.PixelSize: int = 0
        self.MaxWidth: int = 0
        self.Widths: list[int] = None

    @overload
    @staticmethod
    def get_actual_record_size(numGlyphs: int, /) -> int: ...
    @overload
    @staticmethod
    def get_actual_record_size(self) -> int: ...
    @staticmethod
    def get_actual_record_size(numGlyphs: int = ..., /) -> int:
        if isinstance(numGlyphs, HdmxDeviceRecord):
            # The instance overload: the record comes first.
            return HdmxDeviceRecord.get_actual_record_size(len(numGlyphs.Widths))
        return numGlyphs + 2

    @staticmethod
    def read(reader: BigEndianBinaryReader, numGlyphs: int, deviceRecordSize: int) -> HdmxDeviceRecord:
        if deviceRecordSize < HdmxDeviceRecord.get_actual_record_size(numGlyphs):
            raise InvalidOperationException("Wrong hdmx device record size.")
        record = HdmxDeviceRecord()
        record.PixelSize = reader.read_byte()
        record.MaxWidth = reader.read_byte()
        record.Widths = reader.read_bytes(numGlyphs)
        stream = reader.base_stream
        stream.seek(stream.tell() + (deviceRecordSize - HdmxDeviceRecord.get_actual_record_size(numGlyphs)))
        return record

    @overload
    def write(self, writer: BigEndianBinaryWriter, deviceRecordSize: int, /) -> None: ...
    @overload
    def write(self, writer: BigEndianBinaryWriter, /) -> None: ...
    def write(self, writer: BigEndianBinaryWriter, deviceRecordSize: int = ..., /) -> None:
        if deviceRecordSize is ...:
            # The one-argument overload: the fixed part of the record.
            writer.write_byte(self.PixelSize)
            writer.write_byte(self.MaxWidth)
            return
        if deviceRecordSize < HdmxDeviceRecord.get_actual_record_size(len(self.Widths)):
            raise InvalidOperationException("Wrong hdmx device record size.")
        self.write(writer)
        writer.write_bytes(self.Widths)
        # Pad record to deviceRecordSize.
        stream = writer.base_stream
        stream.seek(stream.tell() + (deviceRecordSize - HdmxDeviceRecord.get_actual_record_size(self)))