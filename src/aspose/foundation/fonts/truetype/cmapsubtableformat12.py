from __future__ import annotations

from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.cmap import Cmap
    from aspose.foundation.fonts.truetype.cmapencodingrecord import CmapEncodingRecord
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    Cmap = _lazy_import(globals(), 'Cmap', 'aspose.foundation.fonts.truetype.cmap', 'Cmap')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')


class CmapSubtableFormat12(CmapSubtable):
    def __init__(self, platformId: int, encodingId: int, charMap: SortedIntegerListGeneric[int], language: int) -> None:
        super().__init__(platformId, encodingId, language, charMap)

    @staticmethod
    def read(reader: BigEndianBinaryReader, encodingRecord: CmapEncodingRecord) -> CmapSubtableFormat12:
        reader.base_stream.seek(encodingRecord.position)
        format_ = reader.read_u_int_16()
        reader.read_u_int_16()  # reserved
        reader.read_int_32()  # length
        language = reader.read_int_32()
        nGroups = reader.read_int_32()

        charMap = SortedIntegerListGeneric()
        for i in range(nGroups):
            startCharCode = reader.read_int_32()
            endCharCode = reader.read_int_32()
            startGlyphId = reader.read_int_32()

            if startCharCode > endCharCode or startCharCode < 0 or startGlyphId < 0:
                raise InvalidOperationException("Invalid Format12 'cmap' table entry.")

            for charCode in range(startCharCode, endCharCode + 1):
                charMap[charCode] = startGlyphId
                startGlyphId += 1

        # Explicitly add mapping for missing glyph because it is not required to be in subtable.
        charMap[0xFFFF] = 0

        return CmapSubtableFormat12(encodingRecord.platform_id, encodingRecord.encoding_id, charMap, language)

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(Cmap.CmapFormat12)  # format
        writer.write_u_int_16(0)  # reserved
        writer.write_int_32(16 + 12 * self.char_map.count)
        writer.write_int_32(self.language)
        writer.write_int_32(self.char_map.count)

        for i in range(self.char_map.count):
            charCode = self.char_map.get_key(i)
            glyphId = self.char_map.get_by_index(i)

            writer.write_int_32(charCode)  # startCharCode
            writer.write_int_32(charCode)  # endCharCode
            writer.write_int_32(glyphId)  # startGlyphId