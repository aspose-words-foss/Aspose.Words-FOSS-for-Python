from __future__ import annotations
from aspose.foundation.fonts.truetype.cmapsubtable import CmapSubtable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.cmapencodingrecord import CmapEncodingRecord
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')


class CmapSubtableFormat2(CmapSubtable):
    def __init__(self, platformId: int, encodingId: int, language: int, charMap: SortedIntegerListGeneric[int]) -> None:
        super().__init__(platformId, encodingId, language, charMap)

    @staticmethod
    def add_glyph(bytes: list[int], glyphId: int, charMap: SortedIntegerListGeneric[int], encoding: "TTEncoding") -> None:
        uni_str = encoding.get_string(bytes)
        char_code = unicodeutil.convert_to_utf_32(uni_str, 0)
        if not charMap.contains_key(char_code):
            charMap.add(char_code, glyphId)

    @staticmethod
    def read(reader: BigEndianBinaryReader, encodingRecord: CmapEncodingRecord) -> "CmapSubtableFormat2":
        from aspose.foundation.fonts.truetype.ttencoding import TTEncoding

        char_map = SortedIntegerListGeneric()
        encoding = TTEncoding.get_encoding(encodingRecord.platform_id, encodingRecord.encoding_id)

        reader.base_stream.seek(encodingRecord.position)
        format_ = reader.read_u_int_16()

        reader.read_u_int_16()  # length
        language = reader.read_u_int_16()

        subheader_keys = [reader.read_u_int_16() for _ in range(256)]

        subheader_start_position = reader.base_stream.tell()

        reader.read_u_int_16()  # subheader0FirstCode
        subheader0_entry_count = reader.read_u_int_16()
        subheader0_id_delta = reader.read_int_16()
        subheader0_id_range_offset = reader.read_u_int_16()

        reader.base_stream.seek(reader.base_stream.tell() + subheader0_id_range_offset - 2)
        subheader0_array = [reader.read_u_int_16() for _ in range(subheader0_entry_count)]

        for first_byte in range(256):
            subheader_key = subheader_keys[first_byte]
            if subheader_key == 0:
                glyph_id = subheader0_array[first_byte] + subheader0_id_delta
                CmapSubtableFormat2.add_glyph([first_byte & 0xFF], glyph_id, char_map, encoding)
                continue

            reader.base_stream.seek(subheader_start_position + subheader_key)
            first_code = reader.read_u_int_16()
            entry_count = reader.read_u_int_16()
            id_delta = reader.read_int_16()
            id_range_offset = reader.read_u_int_16()

            if entry_count == 0:
                continue

            reader.base_stream.seek(reader.base_stream.tell() + id_range_offset - 2)
            for second_byte in range(first_code, first_code + entry_count):
                id_ = reader.read_u_int_16()
                if id_ == 0:
                    continue

                glyph_id = id_ + id_delta
                CmapSubtableFormat2.add_glyph([first_byte & 0xFF, second_byte & 0xFF], glyph_id, char_map, encoding)

        return CmapSubtableFormat2(encodingRecord.platform_id, encodingRecord.encoding_id, language, char_map)

    def write(self, writer: BigEndianBinaryWriter) -> None:
        # Currently this format is replaced with format 4 on writing.
        raise NotImplementedException()