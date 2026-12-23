from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')


class CtfGlyphEncoderContext:
    def __init__(self, glyphTable: MemoryStream, pushData: MemoryStream, instructions: MemoryStream) -> None:
        self.__glyph_table_writer: BigEndianBinaryWriter = BigEndianBinaryWriter(glyphTable)
        self.__push_data_writer: BigEndianBinaryWriter = BigEndianBinaryWriter(pushData)
        self.__instructions_writer: BigEndianBinaryWriter = BigEndianBinaryWriter(instructions)

    @property
    def glyph_table_writer(self) -> BigEndianBinaryWriter:
        return self.__glyph_table_writer

    @property
    def instructions_writer(self) -> BigEndianBinaryWriter:
        return self.__instructions_writer

    @property
    def push_data_writer(self) -> BigEndianBinaryWriter:
        return self.__push_data_writer