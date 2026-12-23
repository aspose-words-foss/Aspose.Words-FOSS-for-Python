from __future__ import annotations
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.ss.property.propertysetsection import PropertySetSection
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    PropertySetSection = _lazy_import(globals(), 'PropertySetSection', 'aspose.foundation.ss.property.propertysetsection', 'PropertySetSection')


def _int32(value: int) -> int:
    # An unchecked cast to C# int keeps the low 32 bits.
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _guid_from_bytes(data: list[int]) -> str:
    # new Guid(byte[16]): the first three fields are stored little-endian.
    # Upper-case hex, as the project's GUID constants are written, so that a
    # GUID read from bytes compares equal to the constant of the same value.
    order = (3, 2, 1, 0, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15)
    text = "".join("%02X" % (data[i] & 0xFF) for i in order)
    return f"{text[0:8]}-{text[8:12]}-{text[12:16]}-{text[16:20]}-{text[20:32]}"


def _guid_to_bytes(guid: str) -> list[int]:
    # Guid.ToByteArray(): the inverse of _guid_from_bytes.
    order = (3, 2, 1, 0, 5, 4, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15)
    raw = bytes.fromhex(guid.replace("-", ""))
    return [raw[i] for i in order]


class PropertySet:
    __fmt_id_offset_pair_length: int = 16 + 4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], maxSections: int, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes] = ..., maxSections: int = ..., /) -> None:
        self.__clsid: str = "00000000-0000-0000-0000-000000000000"  # Guid.Empty
        self.__sections: list[PropertySetSection] = []
        if stream is ...:
            return
        if maxSections is ...:
            maxSections = 2
        stream.seek(0)
        reader = BinaryReader(stream, Encoding.unicode)

        # Read property set header
        reader.read_u_int_16()  # byte order
        # I support format version 0 only at the moment.
        fmt = reader.read_u_int_16()
        if fmt != 0:
            raise NotSupportedException("Cannot read property set in this format.")
        reader.read_u_int_32()  # os version
        self.__clsid = _guid_from_bytes(reader.read_bytes(16))
        section_count = reader.read_int_32()  # specified as reserved in MSDN

        # WORDSNET-7686: a count below zero or above maxSections means the
        # property set is corrupted.
        if section_count < 0 or section_count > maxSections:
            # WARN.
            return

        # Read Format Identifier/Offset Pairs of the sections.
        fmt_ids: list[str] = []
        section_offsets: list[int] = []
        for _ in range(section_count):
            fmt_ids.append(_guid_from_bytes(reader.read_bytes(16)))
            section_offsets.append(reader.read_int_32())

        # Read the sections themselves.
        for fmt_id, section_offset in zip(fmt_ids, section_offsets):
            reader.base_stream.seek(section_offset)
            self.__sections.append(PropertySetSection(fmt_id, reader))

    def save(self, stream: typing.IO[bytes]) -> None:
        writer = BinaryWriter(stream, Encoding.unicode)

        # Write header
        writer.write_u_int_16(0xFFFE)  # byte order
        writer.write_u_int_16(0)  # format
        writer.write_u_int_32(0x00020105)  # os version, this is what my WinXP writes.
        writer.write_bytes(_guid_to_bytes(self.__clsid))
        writer.write_int_32(len(self.__sections))  # marked as reserved in MSDN

        # First section will start after the header and after the Format Identifier/Offset Pairs.
        first_section_offset = _int32(
            stream.tell() + self.__fmt_id_offset_pair_length * len(self.__sections)
        )

        # Write Format Identifier/Offset Pairs of the sections. The sections go into a
        # memory buffer first, so its length gives the next section offset.
        sections_stream = MemoryStream()
        for section in self.__sections:
            writer.write_bytes(_guid_to_bytes(section.fmt_id))
            section_offset = _int32(first_section_offset + sections_stream.length)
            writer.write_int_32(section_offset)
            section_data = section.to_byte_array()
            sections_stream.write(section_data, 0, len(section_data))

        # Write the sections
        streams.write(stream, sections_stream.get_buffer(), 0, _int32(sections_stream.length))

    @property
    def sections(self) -> list[PropertySetSection]:
        return self.__sections