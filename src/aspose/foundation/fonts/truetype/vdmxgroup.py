from __future__ import annotations

import dotnet.exceptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.fonts.truetype.vdmxvtable import VdmxVTable
else:
    VdmxVTable = _lazy_import(globals(), 'VdmxVTable', 'aspose.foundation.fonts.truetype.vdmxvtable', 'VdmxVTable')


def _trunc_div(a: int, b: int) -> int:
    # C# integer division: the quotient rounds toward zero, not toward minus infinity.
    if b == 0:
        raise dotnet.exceptions.DivideByZeroException()
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def _element(items: list[VdmxVTable], index: int) -> VdmxVTable:
    # C# array indexing: outside 0..Length-1 it raises; a negative index does not wrap.
    if not 0 <= index < len(items):
        raise dotnet.exceptions.IndexOutOfRangeException()
    return items[index]


class VdmxGroup:
    def __init__(self) -> None:
        self.VTables: list[VdmxVTable] = []
        self.__y_max_multiplier: int = 0
        self.__y_min_multiplier: int = 0

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> VdmxGroup:
        vdmx_group = VdmxGroup()
        v_tables_count = reader.read_u_int_16()
        vdmx_group.VTables = [None] * v_tables_count

        # These values will be recalculated according to the specification below.
        vdmx_group.__y_max_multiplier = reader.read_byte()
        vdmx_group.__y_min_multiplier = reader.read_byte()
        y_max_ratio = 0
        y_min_ratio = 0
        for i in range(v_tables_count):
            vdmx_v_table = VdmxVTable.read(reader)
            vdmx_group.VTables[i] = vdmx_v_table
            pel_height = vdmx_v_table.YPelHeight
            y_max_ratio += _trunc_div(
                (vdmx_v_table.YMax << 16) + _trunc_div(pel_height, 2), pel_height
            )
            y_min_ratio += _trunc_div(
                (vdmx_v_table.YMin << 16) - _trunc_div(pel_height, 2), pel_height
            )

        y_max_ratio = _trunc_div(
            y_max_ratio + _trunc_div(v_tables_count, 2), v_tables_count
        )
        y_min_ratio = _trunc_div(
            y_min_ratio - _trunc_div(v_tables_count, 2), v_tables_count
        )

        # Convert to 21.11 format.
        vdmx_group.__y_max_multiplier = (y_max_ratio + 16) >> 5
        vdmx_group.__y_min_multiplier = (-y_min_ratio + 16) >> 5

        return vdmx_group

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(len(self.VTables))
        writer.write_byte(_element(self.VTables, 0).YPelHeight & 0xFF)
        writer.write_byte(
            _element(self.VTables, len(self.VTables) - 1).YPelHeight & 0xFF
        )
        for vdmx_v_table in self.VTables:
            vdmx_v_table.write(writer)

    @property
    def y_max_multiplier(self) -> int:
        return self.__y_max_multiplier

    @property
    def y_min_multiplier(self) -> int:
        return self.__y_min_multiplier