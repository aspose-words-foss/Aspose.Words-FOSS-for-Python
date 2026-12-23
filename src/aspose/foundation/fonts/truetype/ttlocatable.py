from __future__ import annotations

from typing import overload

from aspose.foundation.fonts.truetype.tttable import TTTable
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from aspose.foundation.collections.auto.intlist import IntList
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')


class TTLocaTable(TTTable):
    __max_short_loca_offset: int = 131070

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isLocaShort: bool, /) -> None: ...
    def __init__(self, isLocaShort: bool = ..., /) -> None:
        super().__init__()
        self.__glyph_locations: IntList = IntList.create_allocated()
        self.__is_loca_short: bool = False
        if isLocaShort is not ...:
            self.__is_loca_short = isLocaShort

    def choose_format(self) -> None:
        max_offset = 0
        for i in range(self.__glyph_locations.count):
            if self.__glyph_locations[i] % 2 != 0:
                # In short loca only even offsets could be defined.
                self.is_loca_short = False
                return
            max_offset = max(max_offset, self.__glyph_locations[i])
        self.is_loca_short = max_offset <= self.__max_short_loca_offset

    @property
    def glyph_locations(self) -> IntList:
        return self.__glyph_locations

    @property
    def is_loca_short(self) -> bool:
        return self.__is_loca_short

    @is_loca_short.setter
    def is_loca_short(self, value: bool) -> None:
        self.__is_loca_short = value

    @staticmethod
    def read(reader: BigEndianBinaryReader, tableLenght: int, isLocaShort: bool) -> TTLocaTable:
        loca = TTLocaTable(isLocaShort)
        if isLocaShort:
            count = tableLenght // 2
            for i in range(count):
                loca.glyph_locations.add(reader.read_u_int_16() * 2)
        else:
            count = tableLenght // 4
            for i in range(count):
                loca.glyph_locations.add(reader.read_int_32())
        return loca

    def write(self, writer: BigEndianBinaryWriter) -> None:
        for i in range(self.__glyph_locations.count):
            if self.is_loca_short:
                location = self.__glyph_locations[i]
                half = abs(location) // 2
                writer.write_int_16(half if location >= 0 else -half)
            else:
                writer.write_int_32(self.__glyph_locations[i])