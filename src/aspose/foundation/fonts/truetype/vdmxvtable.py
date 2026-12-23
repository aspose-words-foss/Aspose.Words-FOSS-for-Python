from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class VdmxVTable:
    def __init__(self) -> None:
        self.YPelHeight: int = 0
        self.YMax: int = 0
        self.YMin: int = 0

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> VdmxVTable:
        vdmx_v_table = VdmxVTable()
        vdmx_v_table.YPelHeight = reader.read_u_int_16()
        vdmx_v_table.YMax = reader.read_int_16()
        vdmx_v_table.YMin = reader.read_int_16()
        return vdmx_v_table

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_u_int_16(self.YPelHeight)
        writer.write_int_16(self.YMax)
        writer.write_int_16(self.YMin)