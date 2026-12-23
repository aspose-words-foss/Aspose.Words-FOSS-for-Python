from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.foundation.fonts.truetype.ttlocatable import TTLocaTable
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    TTLocaTable = _lazy_import(globals(), 'TTLocaTable', 'aspose.foundation.fonts.truetype.ttlocatable', 'TTLocaTable')


class GlyfTableBuilder:
    def __init__(self, padToLocaShort: bool) -> None:
        self.__pad_to_loca_short: bool = padToLocaShort
        self.__glyf_stream: MemoryStream = MemoryStream()
        self.__glyf_writer: BigEndianBinaryWriter = BigEndianBinaryWriter(self.__glyf_stream)
        self.__loca_table: TTLocaTable = TTLocaTable()
        self.__loca_stream: MemoryStream = MemoryStream()

    def build_loca_stream(self) -> None:
        writer = BigEndianBinaryWriter(self.__loca_stream)
        self.__loca_table.write(writer)

    def end_table(self) -> None:
        position = ((self.__glyf_stream.position + 2**31) & 0xFFFFFFFF) - 2**31
        self.__loca_table.glyph_locations.add(position)

    @property
    def glyf_stream(self) -> MemoryStream:
        return self.__glyf_stream

    @property
    def glyf_writer(self) -> BigEndianBinaryWriter:
        return self.__glyf_writer

    @property
    def loca_stream(self) -> MemoryStream:
        return self.__loca_stream

    @property
    def loca_table(self) -> TTLocaTable:
        return self.__loca_table

    def start_glyph(self) -> None:
        position = ((self.__glyf_stream.position + 2**31) & 0xFFFFFFFF) - 2**31
        self.__loca_table.glyph_locations.add(position)

    def write_empty_glyph(self) -> None:
        self.start_glyph()

    def write_glyph(self, glyphData: list[int]) -> None:
        self.start_glyph()
        self.__glyf_stream.write(glyphData, 0, len(glyphData))
        if self.__pad_to_loca_short and self.__glyf_stream.length % 2 == 1:
            self.__glyf_stream.write_byte(0)