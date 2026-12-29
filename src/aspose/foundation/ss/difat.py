import typing

from aspose.foundation.ss import fatentrytype
from aspose.foundation.ss import sector
from aspose.foundation.io import streamutil
from dotnet.encoding import BinaryWriter, Encoding, MemoryStream
from aspose.foundation.ss.header import Header
from aspose.foundation.ss.sectcollection import SectCollection


def read(stream: typing.IO[bytes], difatEntries: int, sectDifStart: int, difatSectors: int) -> SectCollection:
    # Create a stream to read difat into.
    difat_stream = MemoryStream()

    # Used to copy between source and difat streams.
    buf = [0] * sector.SectorSize

    # Read DIFAT from the header
    stream.seek(Header.DifatInHeaderOffset)
    length_in_header = min(difatEntries, Header.MaxDifatEntriesInHeader) * sector.EntrySize
    streamutil.read(stream, buf, 0, length_in_header)

    difat_stream.write(buf, 0, length_in_header)

    # Read additional DIFAT sectors (if present).
    difat_sect = sectDifStart
    sect_read = set()
    for _ in range(difatSectors):
        if difat_sect in sect_read:
            break
        sect_read.add(difat_sect)
        stream.seek(sector.sector_to_offset(difat_sect, True))
        streamutil.read(stream, buf, 0, sector.SectorSize)

        # Last entry in the DIFAT sector is used to find the next DIFAT sector so exclude it.
        chain_pos = sector.DifatEntriesInSector * sector.EntrySize
        difat_stream.write(buf, 0, chain_pos)

        # Retrieve next DIFAT sect from the last entry in the buffer.
        difat_sect = (
            buf[chain_pos]
            | (buf[chain_pos + 1] << 8)
            | (buf[chain_pos + 2] << 16)
            | (buf[chain_pos + 3] << 24)
        ) & 0xFFFFFFFF

    return SectCollection(difat_stream)


def write(stream: typing.IO[bytes], sectFatStart: int, difatEntries: int, header: Header) -> None:
    sect_fat = sectFatStart

    writer = BinaryWriter(stream, Encoding.unicode)

    # Write DIFAT sects into the header
    save_pos = stream.tell()
    stream.seek(Header.DifatInHeaderOffset)
    difat_entries_in_header = min(difatEntries, Header.MaxDifatEntriesInHeader)
    for _ in range(difat_entries_in_header):
        writer.write_u_int_32(sect_fat)
        sect_fat += 1
    sector.pad_free_sect(writer)
    stream.seek(save_pos)

    # Write remaining DIFAT into sectors.
    remaining_difat_entries = difatEntries - difat_entries_in_header
    if remaining_difat_entries > 0:
        header.SectDifStart = sector.offset_to_sector(stream.tell(), True)
        header.CsectDif = 0

        # Loop to create as many DIFAT sectors as needed.
        while remaining_difat_entries > 0:
            difat_entries_in_sector = min(remaining_difat_entries, sector.DifatEntriesInSector)
            for _ in range(difat_entries_in_sector):
                writer.write_u_int_32(sect_fat)
                sect_fat += 1
            sector.pad_free_sect(writer)

            remaining_difat_entries -= difat_entries_in_sector
            header.CsectDif += 1

            # Rewrite the last entry in the DIFAT sector to chain it to the next DIFAT sector.
            stream.seek(stream.tell() - sector.EntrySize)
            if remaining_difat_entries > 0:
                next_difat_sect = sector.offset_to_sector(stream.tell(), True) + 1
                writer.write_u_int_32(next_difat_sect)
            else:
                writer.write_u_int_32(fatentrytype.EndOfChain)
    else:
        header.SectDifStart = fatentrytype.EndOfChain
        header.CsectDif = 0