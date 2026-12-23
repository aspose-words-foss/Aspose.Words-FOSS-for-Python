from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from dotnet.encoding import MemoryStream
else:
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')


class CtfGlyphDecoderContext:
    def __init__(self, glyphTableData: MemoryStream, pushData: MemoryStream, instructions: MemoryStream) -> None:
        self.__glyph_table_reader: BigEndianBinaryReader = BigEndianBinaryReader(glyphTableData)
        self.__push_data_reader: BigEndianBinaryReader = BigEndianBinaryReader(pushData)
        self.__instructions_reader: BigEndianBinaryReader = BigEndianBinaryReader(instructions)

    @property
    def glyph_table_reader(self) -> BigEndianBinaryReader:
        return self.__glyph_table_reader

    @property
    def instructions_reader(self) -> BigEndianBinaryReader:
        return self.__instructions_reader

    @property
    def push_data_reader(self) -> BigEndianBinaryReader:
        return self.__push_data_reader