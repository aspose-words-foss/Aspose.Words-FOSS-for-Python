from __future__ import annotations

from typing import overload

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.cmapencodingrecord import CmapEncodingRecord
    from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
    from aspose.foundation.fonts.truetype.cmapsubtableformat2 import CmapSubtableFormat2
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.truetype.horizontalmetrics import HorizontalMetrics
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.foundation.fonts.truetype.ttglyph import TTGlyph
    from aspose.foundation.fonts.truetype.ttglyphhashtable import TTGlyphHashtable
    from aspose.foundation.fonts.truetype.verticalmetrics import VerticalMetrics
else:
    CmapEncodingRecord = _lazy_import(globals(), 'CmapEncodingRecord', 'aspose.foundation.fonts.truetype.cmapencodingrecord', 'CmapEncodingRecord')
    CmapSubtableFormat2 = _lazy_import(globals(), 'CmapSubtableFormat2', 'aspose.foundation.fonts.truetype.cmapsubtableformat2', 'CmapSubtableFormat2')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    TTGlyph = _lazy_import(globals(), 'TTGlyph', 'aspose.foundation.fonts.truetype.ttglyph', 'TTGlyph')
    TTGlyphHashtable = _lazy_import(globals(), 'TTGlyphHashtable', 'aspose.foundation.fonts.truetype.ttglyphhashtable', 'TTGlyphHashtable')


class Cmap(TTTable):
    CmapFormat4: int = 4
    CmapFormat12: int = 12
    PlatformIdUnicode: int = 0
    PlatformIdMacintosh: int = 1
    PlatformIdMicrosoft: int = 3
    MicrosoftEncodingIdSymbol: int = 0
    MicrosoftEncodingIdUnicodeUcs2: int = 1
    MicrosoftEncodingIdPrc: int = 3
    MicrosoftEncodingIdBig5: int = 4
    MicrosoftEncodingIdUnicodeUcs4: int = 10
    MacintoshEncodingIdRoman: int = 0
    MacintoshEncodingIdJapanese: int = 1
    MacintoshEncodingIdTraditionalChinese: int = 2
    MacintoshEncodingIdKorean: int = 3
    MacintoshEncodingIdSimplifiedChinese: int = 25
    MicrosoftLanguageIdEnglishUs: int = 0x0409
    MacintoshLanguageIdEnglish: int = 0

    def __init__(self, charMap: SortedIntegerListGeneric[int], language: int) -> None:
        super().__init__()
        self.CharMap = charMap
        self._language = language

    def build_glyphs(self, hMetrics: HorizontalMetrics, vMetrics: VerticalMetrics, numGlyphs: int) -> TTGlyphHashtable:
        result = TTGlyphHashtable(numGlyphs)

        for i in range(numGlyphs):
            h_metric = hMetrics.get_h_metric(i)

            if vMetrics is not None:
                v_metric = vMetrics.get_v_metric(i)
                glyph = TTGlyph(i, h_metric.advance_width, h_metric.left_side_bearing,
                                v_metric.AdvanceHeight, v_metric.TopSideBearing)
            else:
                # Use advance width and left side bearing as advance height and top side bearing
                # when the font contains no vertical metrics.
                glyph = TTGlyph(i, h_metric.advance_width, h_metric.left_side_bearing,
                                h_metric.advance_width, h_metric.left_side_bearing)
            result.add_glyph(glyph)

        result.missing_glyph = result.get_glyph_by_index(0)

        # Most of the font has a mapping from 0xFFFF to missing glyph. Add it explicitly to uniformly process the
        # missing glyph for all fonts.
        result.add_char_code_mapping(0xFFFF, 0)

        for i in range(self.CharMap.count):
            char_code = self.CharMap.get_key(i)
            glyph_index = self.CharMap.get_by_index(i)
            if 0 <= glyph_index < numGlyphs:
                result.add_char_code_mapping(char_code, glyph_index)

        return result

    def build_subtables(self) -> list[CmapSubtable]:
        raise NotImplementedError

    @staticmethod
    def get_encoding_records(reader: BigEndianBinaryReader) -> list[CmapEncodingRecord]:
        version = reader.read_u_int_16()
        if version != 0:
            raise InvalidOperationException("Unexpected cmap table version.")
        num_tables = reader.read_u_int_16()

        return Cmap.read_encoding_records(reader, num_tables)

    @property
    def is_symbol_encoding(self) -> bool:
        raise NotImplementedError

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> Cmap:
        version = reader.read_u_int_16()
        if version != 0:
            raise InvalidOperationException("Unexpected cmap table version.")
        num_tables = reader.read_u_int_16()

        records = Cmap.read_encoding_records(reader, num_tables)
        return Cmap.select_cmap_encoding(reader, records)

    @staticmethod
    def read_encoding_records(reader: BigEndianBinaryReader, numTables: int) -> list[CmapEncodingRecord]:
        table_start = reader.base_stream.tell() - 4
        result: list[CmapEncodingRecord] = []

        for _ in range(numTables):
            platform_id = reader.read_u_int_16()
            encoding_id = reader.read_u_int_16()
            offset = reader.read_int_32()

            current_position = reader.base_stream.tell()
            subtable_position = table_start + offset
            reader.base_stream.seek(subtable_position)
            format = reader.read_u_int_16()
            reader.base_stream.seek(current_position)

            result.append(CmapEncodingRecord(platform_id, encoding_id, format, subtable_position))

        return result

    @staticmethod
    def select_cmap_encoding(reader: BigEndianBinaryReader, encodingRecords: list[CmapEncodingRecord]) -> Cmap:
        # Late neighbours of this group, imported where they are needed.
        from aspose.foundation.fonts.truetype.cmapsubtableformat12 import CmapSubtableFormat12
        from aspose.foundation.fonts.truetype.cmapsubtableformat4 import CmapSubtableFormat4
        from aspose.foundation.fonts.truetype.cmapucs2 import CmapUcs2
        from aspose.foundation.fonts.truetype.cmapwinucs4 import CmapWinUcs4

        # First try Windows UCS-4 encoding.
        record = Cmap.try_get_encoding_record(
            encodingRecords, Cmap.PlatformIdMicrosoft, Cmap.MicrosoftEncodingIdUnicodeUcs4, Cmap.CmapFormat12)
        if record is not None:
            subtable = CmapSubtableFormat12.read(reader, record)
            return CmapWinUcs4(subtable.char_map, subtable.language)

        # Then try Windows Symbol encoding.
        record = Cmap.try_get_encoding_record(
            encodingRecords, Cmap.PlatformIdMicrosoft, Cmap.MicrosoftEncodingIdSymbol, Cmap.CmapFormat4)
        if record is not None:
            subtable = CmapSubtableFormat4.read(reader, record)
            return CmapUcs2(subtable.char_map, subtable.language, record.platform_id, record.encoding_id)

        # Then try Windows UCS-2 encoding.
        record = Cmap.try_get_encoding_record(
            encodingRecords, Cmap.PlatformIdMicrosoft, Cmap.MicrosoftEncodingIdUnicodeUcs2, Cmap.CmapFormat4)
        if record is not None:
            subtable = CmapSubtableFormat4.read(reader, record)
            return CmapUcs2(subtable.char_map, subtable.language, record.platform_id, record.encoding_id)

        # Unicode platform: replace it with regular MS Unicode, as PDF validators do not like it.
        record = Cmap.try_get_encoding_record(encodingRecords, Cmap.PlatformIdUnicode, Cmap.CmapFormat4)
        if record is not None:
            subtable = CmapSubtableFormat4.read(reader, record)
            return CmapUcs2(subtable.char_map, subtable.language,
                            Cmap.PlatformIdMicrosoft, Cmap.MicrosoftEncodingIdUnicodeUcs2)

        # Format 2 with PRC encoding: replace it with a regular format 4 subtable with Unicode encoding.
        record = Cmap.try_get_encoding_record(encodingRecords, Cmap.PlatformIdMicrosoft, 2)
        if record is not None:
            subtable = CmapSubtableFormat2.read(reader, record)
            return CmapUcs2(subtable.char_map, subtable.language,
                            Cmap.PlatformIdMicrosoft, Cmap.MicrosoftEncodingIdUnicodeUcs2)

        raise InvalidOperationException("Cannot find a required cmap encoding record.")

    def subset(self, usedChars: SortedIntegerListGeneric[int]) -> None:
        self.CharMap = usedChars

    @overload
    @staticmethod
    def try_get_encoding_record(records: list[CmapEncodingRecord], platformId: int, encodingId: int, format: int, /) -> CmapEncodingRecord: ...
    @overload
    @staticmethod
    def try_get_encoding_record(records: list[CmapEncodingRecord], platformId: int, format: int, /) -> CmapEncodingRecord: ...
    @staticmethod
    def try_get_encoding_record(records: list[CmapEncodingRecord], platformId: int, encodingId: int, format: int = ..., /) -> CmapEncodingRecord:
        if format is ...:
            # Three-argument form (records, platformId, format): the format arrives in encodingId.
            for record in records:
                if record.platform_id == platformId and record.format == encodingId:
                    return record
            return None
        for record in records:
            if record.platform_id == platformId and record.encoding_id == encodingId and record.format == format:
                return record
        return None

    def write(self, writer: BigEndianBinaryWriter) -> None:
        subtables = self.build_subtables()

        subtables_data: list[list[int]] = []
        for i in range(len(subtables)):
            subtables_data.append(subtables[i].write_to_bytes())

        writer.write_int_16(0)  # version
        writer.write_int_16(len(subtables))  # tableCount

        current_subtable_offset = 4 + 8 * len(subtables)
        for i in range(len(subtables)):
            # Write encoding table record.
            writer.write_int_16(subtables[i].platform_id)
            writer.write_int_16(subtables[i].encoding_id)
            writer.write_u_int_32(current_subtable_offset & 0xFFFFFFFF)
            current_subtable_offset += len(subtables_data[i])

        for i in range(len(subtables)):
            writer.write_bytes(subtables_data[i])