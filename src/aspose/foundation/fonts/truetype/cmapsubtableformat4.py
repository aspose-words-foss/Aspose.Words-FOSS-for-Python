from __future__ import annotations

import math
import os

from aspose.foundation.fonts.truetype import cmap
from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.cmapencodingrecord import CmapEncodingRecord
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')


class CmapSubtableFormat4(CmapSubtable):
    def __init__(self, platformId: int, encodingId: int, charMap: SortedIntegerListGeneric[int], language: int) -> None:
        super().__init__(platformId, encodingId, language, CmapSubtableFormat4.filter_supplementary_planes_chars(charMap))

    @staticmethod
    def filter_supplementary_planes_chars(charMap: SortedIntegerListGeneric[int]) -> SortedIntegerListGeneric[int]:
        result = SortedIntegerListGeneric()
        for i in range(charMap.count):
            char_code = charMap.get_key(i)

            # charMap is sorted so we could stop when find first supplementary plane char.
            if unicodeutil.is_supplementary_planes_character(char_code):
                break

            result.add(char_code, charMap.get_by_index(i))
        return result

    @staticmethod
    def read(reader: BigEndianBinaryReader, encodingRecord: CmapEncodingRecord) -> CmapSubtableFormat4:
        char_map = SortedIntegerListGeneric()

        reader.base_stream.seek(encodingRecord.position)
        format_ = reader.read_u_int_16()

        length = reader.read_u_int_16()
        language = reader.read_u_int_16()

        seg_count_x2 = reader.read_u_int_16()
        reader.read_u_int_16()  # searchRange
        reader.read_u_int_16()  # entrySelector
        reader.read_u_int_16()  # rangeShift

        seg_count = seg_count_x2 // 2

        end_codes = CmapSubtableFormat4.read_u_int_16_array(reader, seg_count)  # End characterCode for each segment, last=0xFFFF.
        reader.read_u_int_16()  # Pad
        start_codes = CmapSubtableFormat4.read_u_int_16_array(reader, seg_count)  # Start character code for each segment.
        id_deltas = CmapSubtableFormat4.read_int_16_array(reader, seg_count)  # Delta for all character codes in segment.
        id_range_offsets = CmapSubtableFormat4.read_u_int_16_array(reader, seg_count)  # Offsets into glyphIdArray or 0

        table_end = encodingRecord.position + length
        remaining_bytes = table_end - reader.base_stream.tell()
        # C# integer division truncates toward zero.
        glyph_id_count = remaining_bytes // 2 if remaining_bytes >= 0 else -((-remaining_bytes) // 2)

        # WORDSNET-13043 Resilience: the subtable's length value may be too small.
        extra_bytes_number = 4
        stream = reader.base_stream
        position = stream.tell()
        stream.seek(0, os.SEEK_END)
        stream_length = stream.tell()
        stream.seek(position)
        if table_end + extra_bytes_number <= stream_length:
            glyph_id_count += extra_bytes_number // 2

        glyph_ids = CmapSubtableFormat4.read_u_int_16_array(reader, glyph_id_count)

        for seg_idx in range(seg_count):
            # Loop through all character codes in the segment.
            for char_code in range(start_codes[seg_idx], end_codes[seg_idx] + 1):
                if char_code == 65535:
                    glyph_index = 0
                else:
                    id_range_offset = id_range_offsets[seg_idx]
                    if id_range_offset == 0:
                        glyph_index = (char_code + id_deltas[seg_idx]) & 0xFFFF
                        if glyph_index == 65535:
                            glyph_index = 0
                    elif id_range_offset == 65535:
                        glyph_index = 0
                    else:
                        char_code_offset = char_code - start_codes[seg_idx]
                        glyph_id_idx = (
                            id_range_offsets[seg_idx] // 2
                            + char_code_offset
                            - seg_count
                            + seg_idx
                        )
                        if not (0 <= glyph_id_idx < len(glyph_ids)):
                            raise IndexError("Index was outside the bounds of the array.")
                        glyph_index = glyph_ids[glyph_id_idx]
                        if glyph_index != 0:
                            glyph_index = (glyph_index + id_deltas[seg_idx]) & 0xFFFF

                char_map[char_code] = glyph_index

        return CmapSubtableFormat4(encodingRecord.platform_id, encodingRecord.encoding_id, char_map, language)

    @staticmethod
    def read_int_16_array(reader: BigEndianBinaryReader, count: int) -> list[int]:
        if count < 0:
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        result = [0] * count
        for i in range(count):
            result[i] = reader.read_int_16()
        return result

    @staticmethod
    def read_u_int_16_array(reader: BigEndianBinaryReader, count: int) -> list[int]:
        if count < 0:
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        result = [0] * count
        for i in range(count):
            result[i] = reader.read_u_int_16()
        return result

    def write(self, writer: BigEndianBinaryWriter) -> None:
        table_start = writer.base_stream.tell()

        writer.write_int_16(cmap.Cmap.CmapFormat4)

        # Last segment should always map 0xFFFF char to 0 index.
        last_char_code = 0xFFFF
        last_glyph_index = 0

        # The final endCode value must be 0xFFFF, so that segment is added
        # even when character 0xFFFF is not in the char map.
        char_map = self.char_map
        additional_segment_needed = not char_map.contains_key(last_char_code)

        # These calculations are copied from the TTF spec.
        seg_count = char_map.count + (1 if additional_segment_needed else 0)
        seg_count_x2 = seg_count * 2
        # 2 ^ largest power of 2 <= segCount
        search_range = 2 << int(math.floor(math.log(seg_count) / math.log(2)))
        entry_selector = int(math.log(search_range / 2) / math.log(2))
        range_shift = 2 * seg_count - search_range

        # One segment for each character.
        end_codes = [0] * seg_count
        start_codes = [0] * seg_count
        id_deltas = [0] * seg_count
        id_range_offsets = [0] * seg_count
        for i in range(char_map.count):
            char_code = char_map.get_key(i)
            new_glyph_index = char_map.get_by_index(i)

            end_codes[i] = char_code
            start_codes[i] = char_code
            id_deltas[i] = new_glyph_index - char_code

        if additional_segment_needed:
            end_codes[seg_count - 1] = last_char_code
            start_codes[seg_count - 1] = last_char_code
            id_deltas[seg_count - 1] = last_glyph_index - last_char_code

        length = 8 * 2 + seg_count_x2 * 4

        writer.write_int_16(length)
        writer.write_int_16(self.language)

        writer.write_int_16(seg_count_x2)
        writer.write_int_16(search_range)
        writer.write_int_16(entry_selector)
        writer.write_int_16(range_shift)

        CmapSubtableFormat4.write_int_16_array(end_codes, writer)
        writer.write_int_16(0)
        CmapSubtableFormat4.write_int_16_array(start_codes, writer)
        CmapSubtableFormat4.write_int_16_array(id_deltas, writer)
        CmapSubtableFormat4.write_int_16_array(id_range_offsets, writer)


    @staticmethod
    def write_int_16_array(data: list[int], writer: BigEndianBinaryWriter) -> None:
        for v in data:
            writer.write_int_16(v)