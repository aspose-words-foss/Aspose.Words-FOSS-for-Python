from __future__ import annotations

import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.sfnt.sfntoffsettable import SfntOffsetTable
    from aspose.foundation.fonts.sfnt.sfnttablerecordentry import SfntTableRecordEntry
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SfntOffsetTable = _lazy_import(globals(), 'SfntOffsetTable', 'aspose.foundation.fonts.sfnt.sfntoffsettable', 'SfntOffsetTable')
    SfntTableRecordEntry = _lazy_import(globals(), 'SfntTableRecordEntry', 'aspose.foundation.fonts.sfnt.sfnttablerecordentry', 'SfntTableRecordEntry')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class SfntReader:
    @overload
    def __init__(self, reader: BigEndianBinaryReader, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    def __init__(self, reader: BigEndianBinaryReader | typing.IO[bytes], /) -> None:
        self.__reader: BigEndianBinaryReader = (
            reader if isinstance(reader, BigEndianBinaryReader) else BigEndianBinaryReader(reader)
        )
        self.__offset_table: SfntOffsetTable = None
        self.__table_record_entries: SortedStringListGeneric[SfntTableRecordEntry] = None

    @property
    def base_stream(self) -> typing.IO[bytes]:
        return self.__reader.base_stream

    @property
    def binary_reader(self) -> BigEndianBinaryReader:
        return self.__reader

    @property
    def offset_table(self) -> SfntOffsetTable:
        return self.__offset_table

    def read_header(self) -> None:
        if not self.try_read_header():
            raise InvalidOperationException("The sfnt file is not valid.")

    def read_table(self, tableTag: str) -> list[int]:
        self.seek_to_table(tableTag)

        table_record_entry = dictionaryextension.get_value_or_null(
            self.__table_record_entries, tableTag
        )
        # the C# (int) cast of a uint keeps the low 32 bits
        length = ((table_record_entry.Length + 2**31) & 0xFFFFFFFF) - 2**31
        return self.__reader.read_bytes(length)

    def seek_to_table(self, tableTag: str) -> None:
        table_record_entry = dictionaryextension.get_value_or_null(
            self.__table_record_entries, tableTag
        )
        if table_record_entry is None:
            tag_text = '' if tableTag is None else str(tableTag)
            raise InvalidOperationException(f"Cannot find table '{tag_text}' in the font file.")
        self.__reader.base_stream.seek(table_record_entry.Offset)

    @property
    def table_record_entries(self) -> SortedStringListGeneric[SfntTableRecordEntry]:
        return self.__table_record_entries

    def try_read_header(self) -> bool:
        self.__offset_table = SfntOffsetTable.read(self.__reader)
        if not self.offset_table.is_valid:
            return False

        self.__table_record_entries = SortedStringListGeneric()
        i = 0
        while i < self.offset_table.num_tables:
            table_record_entry = SfntTableRecordEntry.read(self.__reader)
            self.table_record_entries.add(table_record_entry.Tag, table_record_entry)
            i += 1

        return True