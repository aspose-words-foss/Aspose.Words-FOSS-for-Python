from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from dotnet.drawing import Rectangle
    from aspose.foundation.fonts.sfnt.sfnttablerecordentry import SfntTableRecordEntry
    from aspose.foundation.fonts.truetype.ttlocatable import TTLocaTable
else:
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    TTLocaTable = _lazy_import(globals(), 'TTLocaTable', 'aspose.foundation.fonts.truetype.ttlocatable', 'TTLocaTable')


class GlyfTableReader:
    def __init__(self, reader: BigEndianBinaryReader, locaEntry: SfntTableRecordEntry, glyfEntry: SfntTableRecordEntry, isLocaShort: bool) -> None:
        self.__reader: BigEndianBinaryReader = reader
        self.__glyf_entry: SfntTableRecordEntry = glyfEntry
        self.__is_loca_short: bool = isLocaShort
        reader.base_stream.seek(locaEntry.Offset)
        self.__loca_table: TTLocaTable = TTLocaTable.read(self.__reader, locaEntry.Length, isLocaShort)

    def get_glyph_bytes(self, glyphIndex: int) -> list[int]:
        length = self.get_glyph_length(glyphIndex)
        if length == 0:
            return []
        self.locate_glyph(glyphIndex)
        return self.__reader.read_bytes(length)

    def get_glyph_length(self, glyphIndex: int) -> int:
        return self.__loca_table.glyph_locations[glyphIndex + 1] - self.__loca_table.glyph_locations[glyphIndex]

    @property
    def glyph_count(self) -> int:
        return self.__loca_table.glyph_locations.count - 1

    @property
    def is_loca_short(self) -> bool:
        return self.__is_loca_short

    def locate_glyph(self, glyphIndex: int) -> None:
        self.__reader.base_stream.seek(self.__glyf_entry.Offset + self.__loca_table.glyph_locations[glyphIndex])

    def read_glyph_box(self, glyphIndex: int) -> Rectangle:
        glyph_length = self.get_glyph_length(glyphIndex)
        if glyph_length < 10:
            return Rectangle.empty
        self.locate_glyph(glyphIndex)
        self.__reader.read_int_16()  # numberOfContours
        x_min = self.__reader.read_int_16()
        y_min = self.__reader.read_int_16()
        x_max = self.__reader.read_int_16()
        y_max = self.__reader.read_int_16()
        return Rectangle.from_ltrb(x_min, y_min, x_max, y_max)