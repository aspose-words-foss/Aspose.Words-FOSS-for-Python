from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.fonts.truetype.colrbaseglyphrecord import ColrBaseGlyphRecord
    from aspose.foundation.fonts.truetype.colrlayerrecord import ColrLayerRecord
else:
    ColrBaseGlyphRecord = _lazy_import(globals(), 'ColrBaseGlyphRecord', 'aspose.foundation.fonts.truetype.colrbaseglyphrecord', 'ColrBaseGlyphRecord')
    ColrLayerRecord = _lazy_import(globals(), 'ColrLayerRecord', 'aspose.foundation.fonts.truetype.colrlayerrecord', 'ColrLayerRecord')


class ColrTable:
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        table_start_position = reader.base_stream.tell()
        reader.read_u_int_16()  # version
        num_glyph_records = reader.read_int_16()
        glyph_records_offset = reader.read_int_32()
        layer_records_offset = reader.read_int_32()
        num_layer_records = reader.read_u_int_16()

        reader.base_stream.seek(table_start_position + glyph_records_offset)
        if num_glyph_records < 0:
            # .NET throws OverflowException for an array of negative length
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        glyph_records: list[ColrBaseGlyphRecord] = []
        for _ in range(num_glyph_records):
            record = ColrBaseGlyphRecord()
            record.GlyphId = reader.read_u_int_16()
            record.FirstLayerIndex = reader.read_u_int_16()
            record.NumLayers = reader.read_u_int_16()
            glyph_records.append(record)
        self.__glyph_records = glyph_records

        reader.base_stream.seek(table_start_position + layer_records_offset)
        layer_records: list[ColrLayerRecord] = []
        for _ in range(num_layer_records):
            record = ColrLayerRecord()
            record.GlyphId = reader.read_u_int_16()
            record.PaletteIndex = reader.read_u_int_16()
            layer_records.append(record)
        self.__layer_records = layer_records

    @property
    def glyph_records(self) -> list[ColrBaseGlyphRecord]:
        return self.__glyph_records

    @property
    def layer_records(self) -> list[ColrLayerRecord]:
        return self.__layer_records