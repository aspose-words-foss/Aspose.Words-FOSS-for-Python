from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader


class WoffTableDirectory:
    def __init__(self, name: str, offset: int, compLength: int, origLength: int, origChecksum: int) -> None:
        self.__name = name
        self.__offset = offset
        self.__comp_length = compLength
        self.__orig_length = origLength
        self.__orig_checksum = origChecksum

    @property
    def comp_length(self) -> int:
        return self.__comp_length

    @property
    def is_compressed(self) -> bool:
        return self.comp_length != self.orig_length

    @property
    def name(self) -> str:
        return self.__name

    @property
    def offset(self) -> int:
        return self.__offset

    @property
    def orig_checksum(self) -> int:
        return self.__orig_checksum

    @property
    def orig_length(self) -> int:
        return self.__orig_length

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> WoffTableDirectory:
        return WoffTableDirectory(
            WoffTableDirectory.tag_to_string(reader.read_u_int_32()),  # tag - 4-byte sfnt table identifier
            reader.read_u_int_32(),  # offset - Offset to the data, from beginning of WOFF file.
            reader.read_u_int_32(),  # compLength - Length of the compressed data, excluding padding.
            reader.read_u_int_32(),  # origLength - Length of the uncompressed table, excluding padding.
            reader.read_u_int_32(),  # origChecksum - Checksum of the uncompressed table.
        )

    @staticmethod
    def tag_to_string(tag: int) -> str:
        # Convert bytes to chars in big-endian order (high-order byte becomes the first char).
        chars = ['\0'] * 4  # sizeof(uint)
        for i in range(len(chars) - 1, -1, -1):
            chars[i] = chr(tag & 0xFF)
            tag >>= 8
        return ''.join(chars)