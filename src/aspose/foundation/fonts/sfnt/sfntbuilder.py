from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.fonts.ifontbuilder import IFontBuilder
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.foundation.fonts.sfnt.sfntoffsettable import SfntOffsetTable
    from aspose.foundation.fonts.sfnt.sfnttablerecordentry import SfntTableRecordEntry
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    SfntOffsetTable = _lazy_import(globals(), 'SfntOffsetTable', 'aspose.foundation.fonts.sfnt.sfntoffsettable', 'SfntOffsetTable')
    SfntTableRecordEntry = _lazy_import(globals(), 'SfntTableRecordEntry', 'aspose.foundation.fonts.sfnt.sfnttablerecordentry', 'SfntTableRecordEntry')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class SfntBuilder(IFontBuilder):
    @overload
    def __init__(self, sfntVersion: int, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, sfntVersion: int = ..., /) -> None:
        self.__sfnt_version: int = SfntOffsetTable.SfntVersion1
        self.__tables: SortedStringListGeneric[list[int]] = SortedStringListGeneric(True)
        if sfntVersion is not ...:
            self.__sfnt_version = sfntVersion

    def add_table(self, tag: str, tableData: list[int]) -> None:
        self.__tables.add(tag, tableData)

    @staticmethod
    def pad_table(writer: BigEndianBinaryWriter) -> None:
        streamutil.seek_to_next_page(writer.base_stream, 4)

    @property
    def sfnt_version(self) -> int:
        return self.__sfnt_version

    @sfnt_version.setter
    def sfnt_version(self, value: int) -> None:
        self.__sfnt_version = value

    def write_file_to_byte_array(self) -> list[int]:
        with MemoryStream() as stream:
            self.write_file_to_stream(stream)
            return stream.to_array()

    def write_file_to_stream(self, stream: typing.IO[bytes]) -> None:
        writer = BigEndianBinaryWriter(stream)

        offset_table = SfntOffsetTable()
        offset_table.version = self.__sfnt_version
        offset_table.num_tables = self.__tables.count & 0xFFFF
        offset_table.write(writer)

        current_table_offset = (
            stream.tell() + SfntTableRecordEntry.StructureSize * self.__tables.count
        ) & 0xFFFFFFFF
        current_table_record_offset = stream.tell()

        # The table records are written in ascending tag order, which the sorted
        # list enumerates.
        for pair in self.__tables:
            stream.seek(current_table_record_offset)
            table_data = pair.value
            table_record_entry = SfntTableRecordEntry()
            table_record_entry.Tag = pair.key
            table_record_entry.Length = len(table_data) & 0xFFFFFFFF
            table_record_entry.Offset = current_table_offset
            table_record_entry.Checksum = SfntTableRecordEntry.calculate_checksum(table_data)
            table_record_entry.write(writer)
            current_table_record_offset = stream.tell()

            stream.seek(current_table_offset)
            writer.write_bytes(table_data, 0, len(table_data))
            SfntBuilder.pad_table(writer)
            current_table_offset = stream.tell() & 0xFFFFFFFF