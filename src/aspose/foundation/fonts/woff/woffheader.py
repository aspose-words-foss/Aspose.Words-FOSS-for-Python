from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader


class WoffHeader:
    def __init__(self, numTables: int) -> None:
        self.__num_tables = numTables

    @property
    def num_tables(self) -> int:
        return self.__num_tables

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> WoffHeader:
        signature = reader.read_u_int_32()  # signature - 0x774F4646 'wOFF'
        if signature != 0x774F4646:
            return None
        reader.read_u_int_32()  # flavor - the "sfnt version" of the input font
        reader.read_u_int_32()  # length - total size of the WOFF file
        numTables = reader.read_u_int_16()  # numTables - number of entries in the table directory
        reader.read_u_int_16()  # reserved - set to zero
        reader.read_u_int_32()  # totalSfntSize - total size of the uncompressed font data
        reader.read_u_int_16()  # majorVersion - major version of the WOFF file
        reader.read_u_int_16()  # minorVersion - minor version of the WOFF file
        reader.read_u_int_32()  # metaOffset - offset to the metadata block
        reader.read_u_int_32()  # metaLength - length of the compressed metadata block
        reader.read_u_int_32()  # metaOrigLength - uncompressed size of the metadata block
        reader.read_u_int_32()  # privOffset - offset to the private data block
        reader.read_u_int_32()  # privLength - length of the private data block
        return WoffHeader(numTables)