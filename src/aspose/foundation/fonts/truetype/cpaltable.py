from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.drawing.drcolor import DrColor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


class CpalTable:
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        table_start_position = reader.base_stream.tell()
        reader.read_u_int_16()  # version
        num_palette_entries = reader.read_u_int_16()
        reader.read_u_int_16()  # numPalettes
        reader.read_u_int_16()  # numColorRecords
        color_records_array_offset = reader.read_int_32()

        # For now read only first palette.
        palette_0_color_record_index = reader.read_u_int_16()
        reader.base_stream.seek(
            table_start_position
            + color_records_array_offset
            + palette_0_color_record_index * 4
        )
        self.__palette_colors = [None] * num_palette_entries
        for i in range(num_palette_entries):
            b = reader.read_byte()
            g = reader.read_byte()
            r = reader.read_byte()
            a = reader.read_byte()
            self.__palette_colors[i] = DrColor(a, r, g, b)

    @property
    def palette_colors(self) -> list[DrColor]:
        return self.__palette_colors