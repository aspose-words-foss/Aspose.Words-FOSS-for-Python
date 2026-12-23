from __future__ import annotations

from aspose.foundation.fonts.truetype.glyftablerecord import GlyfTableRecord
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.componentglyphrecord import ComponentGlyphRecord
    from dotnet.encoding import MemoryStream
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    ComponentGlyphRecord = _lazy_import(globals(), 'ComponentGlyphRecord', 'aspose.foundation.fonts.truetype.componentglyphrecord', 'ComponentGlyphRecord')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class CompositeGlyfTableRecord(GlyfTableRecord):
    def __init__(self) -> None:
        super().__init__()
        self.__components = []
        self.__instructions = None

    def build_components_data(self) -> list[int]:
        with MemoryStream() as stream:
            writer = BigEndianBinaryWriter(stream)
            for component in self.__components:
                component.write(writer)
            return stream.to_array()

    @property
    def components(self) -> list[ComponentGlyphRecord]:
        return self.__components

    @property
    def instructions(self) -> list[int]:
        return self.__instructions

    @instructions.setter
    def instructions(self, value: list[int]) -> None:
        self.__instructions = value

    def read_components(self, reader: BigEndianBinaryReader) -> None:
        while True:
            component = ComponentGlyphRecord.read(reader)
            self.__components.append(component)
            if not component.more_components:
                break

    @staticmethod
    def read_composite_record(reader: BigEndianBinaryReader) -> CompositeGlyfTableRecord:
        result = CompositeGlyfTableRecord()
        result.read_header(reader)
        result.read_components(reader)

        if result.we_have_instructions:
            num_instructions = reader.read_u_int_16()
            result.instructions = reader.read_bytes(num_instructions)

        return result

    @property
    def we_have_instructions(self) -> bool:
        count = len(self.__components)
        return count > 0 and self.__components[count - 1].we_have_instructions

    def write(self, writer: BigEndianBinaryWriter) -> None:
        self.write_num_contours_and_bounding_box(writer)

        for component in self.__components:
            component.write(writer)

        if self.we_have_instructions:
            writer.write_u_int_16(len(self.__instructions))
            writer.write_bytes(self.__instructions, 0, len(self.__instructions))