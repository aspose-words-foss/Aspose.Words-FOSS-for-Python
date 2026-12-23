from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader


class TtcReader:
    def __init__(self, reader: BigEndianBinaryReader) -> None:
        self.__reader: BigEndianBinaryReader = reader
        self.__number_of_fonts: int = 0
        self.__offset_tables: list[int] | None = None

    @property
    def number_of_fonts(self) -> int:
        return self.__number_of_fonts

    @property
    def offset_tables(self) -> list[int]:
        return self.__offset_tables

    @offset_tables.setter
    def offset_tables(self, value: list[int]) -> None:
        self.__offset_tables = value

    def seek_to_font(self, fontIndex: int) -> None:
        offset_tables = self.offset_tables
        if not (0 <= fontIndex < len(offset_tables)):
            # C# throws IndexOutOfRangeException here; IndexError stands in for it,
            # as dotnet.exceptions is not among the externals of this group.
            raise IndexError("Index was outside the bounds of the array.")
        offset = offset_tables[fontIndex]
        self.__reader.base_stream.seek(offset)

    def try_read_header(self) -> bool:
        # According to TTC specification TTC header is always located at the beginning of the file.
        self.__reader.base_stream.seek(0)
        ttcf_tag = "".join(self.__reader.read_byte_chars(4))
        if ttcf_tag != "ttcf":
            return False

        font_version = self.__reader.read_int_32()
        if (font_version != 0x00010000) and (font_version != 0x00020000):
            return False

        self.__number_of_fonts = self.__reader.read_int_32()
        if self.__number_of_fonts <= 0:
            return False

        self.offset_tables = [0] * self.number_of_fonts

        for i in range(self.number_of_fonts):
            self.offset_tables[i] = self.__reader.read_u_int_32()

        # TTC header version 2.0 has 3 extra fields.
        if 0x00020000 == font_version:
            self.__reader.read_u_int_32()    # ULONG ulDsigTag.
            self.__reader.read_u_int_32()    # ULONG ulDsigTag.
            self.__reader.read_u_int_32()    # ULONG ulDsigOffset.
        return True