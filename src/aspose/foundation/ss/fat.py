from __future__ import annotations
import typing

from aspose.foundation.ss.sectcollection import SectCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss import difat as difat_mod
    from aspose.foundation.ss import fatentrytype
    from aspose.foundation.ss import header as header_mod
    from aspose.foundation.base import mathutil
    from aspose.foundation.ss import sector
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.ss.header import Header
else:
    difat_mod = _lazy_import(globals(), 'difat_mod', 'aspose.foundation.ss', 'difat')
    fatentrytype = _lazy_import(globals(), 'fatentrytype', 'aspose.foundation.ss', 'fatentrytype')
    header_mod = _lazy_import(globals(), 'header_mod', 'aspose.foundation.ss', 'header')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


class Fat(SectCollection):
    def __init__(self, stream: typing.IO[bytes], header: Header) -> None:
        super().__init__()
        self.__stream: typing.IO[bytes] = stream
        self.__header: Header = header

    def read(self) -> None:
        difat = difat_mod.read(
            self.__stream,
            self.__header.CsectFat,
            self.__header.SectDifStart,
            self.__header.CsectDif,
        )

        # Cache each FAT sector to read FAT entries from it, not from the stream. This is quicker.
        fat_cache = [0] * sector.SectorSize
        fat_reader = BinaryReader(MemoryStream(fat_cache), Encoding.unicode)

        for difat_idx in range(self.__header.CsectFat):
            self.__stream.seek(sector.sector_to_offset(difat[difat_idx], True))
            streamutil.try_read(self.__stream, fat_cache, 0, sector.SectorSize)

            fat_reader.base_stream.seek(0)
            for _ in range(sector.FatEntriesInSector):
                self.add(fat_reader.read_u_int_32())

    def write(self) -> None:
        src_stream = super().to_memory_stream()
        writer = BinaryWriter(self.__stream, Encoding.unicode)

        # Remember where the fat starts in the file.
        sect_fat_start = sector.offset_to_sector(self.__stream.tell(), True)

        # The goal is to make sure that the fat contains an entry for every sector in the
        # file including data, fat and difat sectors.
        fat_entries_for_data = self.count
        fat_entries_for_fat = mathutil.div_up(
            fat_entries_for_data, sector.FatEntriesInSector
        )

        # WORDSNET-1016 sending document via Outlook resulting in corruption of the file.
        # There were 0x80 fat entries for data. This requires a complete 1 sector of fat.
        # But when we write 0x81 fat entries, it actually requires 2 sectors of fat.
        # So we have to recalculate the required number of sectors for the fat once again.
        fat_entries_for_fat = mathutil.div_up(
            fat_entries_for_data + fat_entries_for_fat, sector.FatEntriesInSector
        )

        # Write fat entries for data. (int)srcStream.Length keeps the low 32 bits of the length.
        src_length = ((src_stream.length + 2**31) & 0xFFFFFFFF) - 2**31
        streams.write(self.__stream, src_stream.get_buffer(), 0, src_length)

        # The (UInt32) casts of the FatEntryType values keep their low 32 bits.
        fat_sect = fatentrytype.FatSect & 0xFFFFFFFF
        dif_sect = fatentrytype.DifSect & 0xFFFFFFFF

        # Write fat entries for fat itself
        for _ in range(fat_entries_for_fat):
            writer.write_u_int_32(fat_sect)

        # Figure out whether need DIFAT sectors or not.
        difat_entries = mathutil.div_up(
            fat_entries_for_data + fat_entries_for_fat, sector.FatEntriesInSector
        )
        if difat_entries > header_mod.Header.MaxDifatEntriesInHeader:
            # Need DIFAT.
            fat_entries_for_difat = mathutil.div_up(
                difat_entries - header_mod.Header.MaxDifatEntriesInHeader,
                sector.DifatEntriesInSector,
            )

            # I don't fully understand this myself, but seems this is needed (TestBigExcel).
            for _ in range(fat_entries_for_difat):
                writer.write_u_int_32(fat_sect)

            # Write fat entries for difat
            for _ in range(fat_entries_for_difat):
                writer.write_u_int_32(dif_sect)

            difat_entries = mathutil.div_up(
                fat_entries_for_data + fat_entries_for_fat + fat_entries_for_difat,
                sector.FatEntriesInSector,
            )

        self.__header.CsectFat = difat_entries
        sector.pad_free_sect(writer)

        difat_mod.write(self.__stream, sect_fat_start, difat_entries, self.__header)