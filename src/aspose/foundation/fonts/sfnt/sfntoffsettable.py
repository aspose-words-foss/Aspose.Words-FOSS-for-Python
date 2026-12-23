from __future__ import annotations

import math

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter


def _cs_int32(value: float) -> int:
    # C# (int) cast of a double: NaN gives 0, the rest truncates toward zero and saturates.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _cs_log(value: float) -> float:
    # .NET Math.Log of a double: log(0) is -Infinity, a negative value gives NaN.
    if math.isnan(value) or value < 0.0:
        return math.nan
    if value == 0.0:
        return -math.inf
    if math.isinf(value):
        return math.inf
    return math.log(value)


def _cs_floor(value: float) -> float:
    # .NET Math.Floor of a double: NaN and the infinities stay as they are.
    if math.isnan(value) or math.isinf(value):
        return value
    return float(math.floor(value))


class SfntOffsetTable:
    SfntVersion1: int = 0x00010000
    SfntVersionOtto: int = 0x4f54544f

    def __init__(self) -> None:
        self.__version = 0
        self.__num_tables = 0
        self.__search_range = 0
        self.__entry_selector = 0
        self.__range_shift = 0

    @property
    def entry_selector(self) -> int:
        return self.__entry_selector

    @entry_selector.setter
    def entry_selector(self, value: int) -> None:
        self.__entry_selector = value

    @property
    def is_valid(self) -> bool:
        return (
            self.version == SfntOffsetTable.SfntVersion1
            or self.version == SfntOffsetTable.SfntVersionOtto
        ) and self.num_tables > 0

    @property
    def num_tables(self) -> int:
        return self.__num_tables

    @num_tables.setter
    def num_tables(self, value: int) -> None:
        self.__num_tables = value

    @property
    def range_shift(self) -> int:
        return self.__range_shift

    @range_shift.setter
    def range_shift(self, value: int) -> None:
        self.__range_shift = value

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> SfntOffsetTable:
        result = SfntOffsetTable()
        result.version = reader.read_int_32()
        result.num_tables = reader.read_u_int_16()
        result.search_range = reader.read_u_int_16()
        result.entry_selector = reader.read_u_int_16()
        result.range_shift = reader.read_u_int_16()
        return result

    @property
    def search_range(self) -> int:
        return self.__search_range

    @search_range.setter
    def search_range(self, value: int) -> None:
        self.__search_range = value

    @property
    def version(self) -> int:
        return self.__version

    @version.setter
    def version(self, value: int) -> None:
        self.__version = value

    def write(self, writer: BigEndianBinaryWriter) -> None:
        writer.write_int_32(self.version)
        writer.write_u_int_16(self.num_tables)

        # int entrySelector = (int)Math.Floor(Math.Log(NumTables, 2));
        entry_selector = _cs_int32(_cs_floor(_cs_log(float(self.num_tables)) / _cs_log(2.0)))
        # int searchRange = (int)Math.Pow(2, entrySelector) * 16;
        search_range = _cs_int32(math.pow(2.0, entry_selector)) * 16
        # int rangeShift = NumTables * 16 - searchRange;
        range_shift = self.num_tables * 16 - search_range

        writer.write_u_int_16(search_range)
        writer.write_u_int_16(entry_selector)
        writer.write_u_int_16(range_shift)