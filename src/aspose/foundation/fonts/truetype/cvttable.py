from __future__ import annotations

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


class CvtTable(TTTable):
    __values: list[int] | None = None

    @staticmethod
    def read(reader: BigEndianBinaryReader, tableLength: int) -> CvtTable:
        table = CvtTable()
        wrapped = ((tableLength + 2**31) & 0xFFFFFFFF) - 2**31  # (int)tableLength
        quotient = abs(wrapped) // 2
        size = quotient if wrapped >= 0 else -quotient  # C# '/' truncates toward zero
        if size < 0:
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        table.values = [0] * size
        for i in range(len(table.values)):
            table.values[i] = reader.read_int_16()
        return table

    @property
    def values(self) -> list[int]:
        return self.__values

    @values.setter
    def values(self, value: list[int]) -> None:
        self.__values = value

    def write(self, writer: BigEndianBinaryWriter) -> None:
        for i in range(len(self.values)):
            writer.write_int_16(self.values[i])