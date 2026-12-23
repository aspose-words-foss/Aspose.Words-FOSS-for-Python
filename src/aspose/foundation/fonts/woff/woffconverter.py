import os
import typing

from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.fonts.sfnt.sfntbuilder import SfntBuilder
from aspose.foundation.fonts.woff.woffheader import WoffHeader
from aspose.foundation.fonts.woff.wofftabledirectory import WoffTableDirectory
from aspose.foundation.common.zipmethod import ZipMethod
from aspose.foundation.common.ziputilpal import inflate


def convert(woffStream: typing.IO[bytes]) -> list[int]:
    woffBinaryReader = BigEndianBinaryReader(woffStream)
    header = WoffHeader.read(woffBinaryReader)
    if header is None:
        return None

    woffTables = read_table_directories(woffBinaryReader, header.num_tables)
    sfntBuilder = SfntBuilder()

    for table in woffTables:
        woffBinaryReader.base_stream.seek(table.offset, os.SEEK_SET)
        tableData = woffBinaryReader.read_bytes(((table.comp_length + 2**31) & 0xFFFFFFFF) - 2**31)
        if table.is_compressed:
            tableData = inflate(tableData, ((table.orig_length + 2**31) & 0xFFFFFFFF) - 2**31, ZipMethod.Zlib)
        sfntBuilder.add_table(table.name, tableData)

    return sfntBuilder.write_file_to_byte_array()


def read_table_directories(reader: BigEndianBinaryReader, tableCount: int) -> list[WoffTableDirectory]:
    tableDirectories = [None] * tableCount
    for i in range(tableCount):
        tableDirectories[i] = WoffTableDirectory.read(reader)
    return tableDirectories