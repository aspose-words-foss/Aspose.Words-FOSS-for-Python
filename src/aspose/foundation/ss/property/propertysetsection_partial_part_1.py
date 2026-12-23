from __future__ import annotations

import datetime
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.base.datetimeutil import to_file_time_utc
    from aspose.foundation.ss.property.propidoffset import PropIdOffset
    from aspose.foundation.io.streamutil import seek_to_next_page
else:
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    to_file_time_utc = _lazy_import(globals(), 'to_file_time_utc', 'aspose.foundation.base.datetimeutil', 'to_file_time_utc')
    PropIdOffset = _lazy_import(globals(), 'PropIdOffset', 'aspose.foundation.ss.property.propidoffset', 'PropIdOffset')
    seek_to_next_page = _lazy_import(globals(), 'seek_to_next_page', 'aspose.foundation.io.streamutil', 'seek_to_next_page')

if TYPE_CHECKING:
    from aspose.foundation.ss.property.propertycollection import PropertyCollection

# OLE VarEnum values used by the property set format.
_VT_I2 = 2
_VT_I4 = 3
_VT_R8 = 5
_VT_BOOL = 11
_VT_VARIANT = 12
_VT_UI4 = 19
_VT_LPSTR = 30
_VT_LPWSTR = 31
_VT_FILETIME = 64
_VT_BLOB = 65
_VT_VECTOR = 0x1000


class PropertySetSection_partial_part_1:

    @property
    def code_page(self) -> int:
        return self._PropertySetSection__code_page

    def to_byte_array(self) -> list[int]:
        from aspose.foundation.ss.property.propertysetsection import PropertySetSection

        stream = MemoryStream()
        writer = BinaryWriter(stream)

        # Size and Count.
        section_header_size = 4 + 4
        # PropertyId and Offset
        prop_id_offset_size = 4 + 4

        props = self._PropertySetSection__properties
        first_property_offset = (
            section_header_size
            + prop_id_offset_size
            + prop_id_offset_size * props.count
        )

        # Add one entry for dictionary of property names if we are writing it.
        is_writing_prop_names = props.has_names or (
            self._PropertySetSection__fmt_id == PropertySetSection.FMTID_UserDefined
        )
        if is_writing_prop_names:
            first_property_offset += prop_id_offset_size

        stream.position = first_property_offset

        code_page = self._PropertySetSection__code_page
        code_page_prop_id = PropertySetSection._PropertySetSection__code_page_prop_id
        dictionary_prop_id = PropertySetSection._PropertySetSection__dictionary_prop_id
        prop_value_alignment = PropertySetSection._PropertySetSection__prop_value_alignment

        prop_id_offsets: list[PropIdOffset] = []

        if is_writing_prop_names:
            prop_id_offsets.append(PropIdOffset(dictionary_prop_id, int(stream.position)))
            PropertySetSection_partial_part_1.write_prop_names(writer, props, code_page)

        # Write code page: the value is a (short), so it is VT_I2 and it is aligned.
        prop_id_offsets.append(PropIdOffset(code_page_prop_id, int(stream.position)))
        short_code_page = ((code_page + 0x8000) & 0xFFFF) - 0x8000
        writer.write_int_32(_VT_I2)
        writer.write_int_16(short_code_page)
        seek_to_next_page(writer.base_stream, prop_value_alignment)

        # Write properties and remember their offsets.
        for i in range(props.count):
            prop = props[i]
            prop_id_offsets.append(PropIdOffset(prop.id, int(stream.position)))
            PropertySetSection_partial_part_1.write_prop_value(writer, prop.value, code_page, True)

        # Write section header.
        stream.position = 0
        writer.write_int_32(int(stream.length))
        writer.write_int_32(len(prop_id_offsets))

        # Write prop offsets.
        for prop_id_offset in prop_id_offsets:
            prop_id_offset.write(writer)

        return stream.to_array()

    @staticmethod
    def write_lpstr(writer: BinaryWriter, s: str, codePage: int) -> None:
        # Add terminating zero.
        s = s + "\0"
        data = Encoding.get_encoding(codePage).get_bytes(s)
        # For an LPSTR a count of BYTES that includes a terminating zero is stored.
        writer.write_int_32(len(data))
        writer.write_bytes(data)

    @staticmethod
    def write_lpwstr(writer: BinaryWriter, s: str) -> None:
        # For an LPWSTR we need to write count of CHARS including zero terminator.
        data = Encoding.unicode.get_bytes(s)
        # UTF-16 code units: two bytes each.
        writer.write_int_32(len(data) // 2 + 1)  # One extra for terminator.
        writer.write_bytes(data)
        writer.write_int_16(0)  # Terminating null.

    @staticmethod
    def write_prop_names(writer: BinaryWriter, props: PropertyCollection, codePage: int) -> None:
        writer.write_int_32(props.count_of_properties_with_names)
        for i in range(props.count):
            prop = props[i]
            if prop.has_name:
                writer.write_int_32(prop.id)
                PropertySetSection_partial_part_1.write_string(writer, prop.name, codePage)

    @staticmethod
    def write_prop_value(writer: BinaryWriter, value: object, codePage: int, isAlignRequired: bool) -> None:
        from aspose.foundation.ss.property.propertysetsection import PropertySetSection

        unicode_code_page = PropertySetSection._PropertySetSection__unicode_code_page

        # bool is checked before int: in Python a bool is an int.
        if isinstance(value, str):
            writer.write_int_32(_VT_LPWSTR if codePage == unicode_code_page else _VT_LPSTR)
            PropertySetSection_partial_part_1.write_string(writer, value, codePage)
        elif isinstance(value, bool):
            writer.write_int_32(_VT_BOOL)
            writer.write_int_16(-1 if value else 0)
        elif isinstance(value, int):
            writer.write_int_32(_VT_I4)
            writer.write_int_32(value)
        elif isinstance(value, float):
            writer.write_int_32(_VT_R8)
            writer.write_double(value)
        elif isinstance(value, datetime.datetime):
            writer.write_int_32(_VT_FILETIME)
            if value != datetime.datetime.min:
                writer.write_int_64(to_file_time_utc(value, "dateTime"))
            else:
                writer.write_int_64(0)
        elif isinstance(value, (bytes, bytearray, memoryview)) or (
            isinstance(value, list)
            and len(value) > 0
            and all(isinstance(b, int) and not isinstance(b, bool) and 0 <= b <= 0xFF for b in value)
        ):
            # A C# byte[] is a list[int] in the port (dotnet.encoding's convention): VT_BLOB.
            data = list(value)
            writer.write_int_32(_VT_BLOB)
            writer.write_int_32(len(data))
            writer.write_bytes(data)
        elif isinstance(value, list) and all(isinstance(s, str) for s in value):
            # This code presumes we are writing TitlesofParts.
            writer.write_int_32(
                _VT_VECTOR | (_VT_LPWSTR if codePage == unicode_code_page else _VT_LPSTR)
            )
            writer.write_int_32(len(value))
            for s in value:
                PropertySetSection_partial_part_1.write_string(writer, s, codePage)
        elif isinstance(value, list):
            # This code presumes we are writing HeadingPairs.
            writer.write_int_32(_VT_VECTOR | _VT_VARIANT)
            writer.write_int_32(len(value))
            for item in value:
                PropertySetSection_partial_part_1.write_prop_value(writer, item, codePage, False)
        else:
            raise NotSupportedException("Do not know how to write a property value of this type.")

        if isAlignRequired:
            seek_to_next_page(
                writer.base_stream,
                PropertySetSection._PropertySetSection__prop_value_alignment,
            )

    @staticmethod
    def write_string(writer: BinaryWriter, s: str, codePage: int) -> None:
        from aspose.foundation.ss.property.propertysetsection import PropertySetSection

        if codePage == PropertySetSection._PropertySetSection__unicode_code_page:
            # When code page is Unicode, LPWSTR strings are padded to 32 bits.
            PropertySetSection_partial_part_1.write_lpwstr(writer, s)
            seek_to_next_page(
                writer.base_stream,
                PropertySetSection._PropertySetSection__prop_value_alignment,
            )
        else:
            PropertySetSection_partial_part_1.write_lpstr(writer, s, codePage)