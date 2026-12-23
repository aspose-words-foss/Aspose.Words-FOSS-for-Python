from typing import overload

from aspose.foundation.ss import fatentrytype
from dotnet.encoding import BinaryWriter

SectorSize: int = 512
MiniSectorSize: int = 64
EntrySize: int = 4
FatEntriesInSector: int = SectorSize // EntrySize
DifatEntriesInSector: int = FatEntriesInSector - 1


def offset_to_sector(offset: int, isNormalSector: bool) -> int:
    # C# integer division truncates toward zero; the uint cast keeps the low 32 bits.
    if isNormalSector:
        quotient = abs(offset) // SectorSize
        if offset < 0:
            quotient = -quotient
        return (quotient - 1) & 0xFFFFFFFF
    quotient = abs(offset) // MiniSectorSize
    if offset < 0:
        quotient = -quotient
    return quotient & 0xFFFFFFFF


def pad_free_sect(writer: BinaryWriter) -> None:
    while writer.base_stream.tell() % SectorSize != 0:
        writer.write_u_int_32(fatentrytype.FreeSect & 0xFFFFFFFF)


@overload
def sector_to_offset(sect: int, sectorSize: int, /) -> int: ...
@overload
def sector_to_offset(sect: int, isNormalSector: bool, /) -> int: ...
def sector_to_offset(sect: int, sectorSize: int | bool, /) -> int:
    # A bool selects the sector kind; an int is compared with SectorSize.
    if isinstance(sectorSize, bool):
        normal = sectorSize
    else:
        normal = sectorSize == SectorSize
    # uint arithmetic: the masks keep the low 32 bits, as the uint cast does.
    if normal:
        return ((sect + 1) * SectorSize) & 0xFFFFFFFF
    return (sect * MiniSectorSize) & 0xFFFFFFFF