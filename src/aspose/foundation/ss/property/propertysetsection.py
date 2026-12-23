from __future__ import annotations
import datetime
from typing import overload

from aspose.foundation.ss.property.propertysetsection_partial_part_1 import PropertySetSection_partial_part_1
from aspose.foundation.collections.dictionaryextension import get_value_or_null
from aspose.foundation.base.mathutil import is_odd
from aspose.foundation.base.stringutil import has_chars
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.ss.property.property import Property
    from aspose.foundation.ss.property.propertycollection import PropertyCollection
    from aspose.foundation.ss.property.propidoffset import PropIdOffset
    from aspose.foundation.base.datetimeutil import from_file_time_utc
    from aspose.foundation.io.streamutil import has_enough_bytes_to_read
    from aspose.foundation.io.streamutil import seek_to_next_page
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    Property = _lazy_import(globals(), 'Property', 'aspose.foundation.ss.property.property', 'Property')
    PropertyCollection = _lazy_import(globals(), 'PropertyCollection', 'aspose.foundation.ss.property.propertycollection', 'PropertyCollection')
    PropIdOffset = _lazy_import(globals(), 'PropIdOffset', 'aspose.foundation.ss.property.propidoffset', 'PropIdOffset')
    from_file_time_utc = _lazy_import(globals(), 'from_file_time_utc', 'aspose.foundation.base.datetimeutil', 'from_file_time_utc')
    has_enough_bytes_to_read = _lazy_import(globals(), 'has_enough_bytes_to_read', 'aspose.foundation.io.streamutil', 'has_enough_bytes_to_read')
    seek_to_next_page = _lazy_import(globals(), 'seek_to_next_page', 'aspose.foundation.io.streamutil', 'seek_to_next_page')


class PropertySetSection(PropertySetSection_partial_part_1):
    __default_code_page: int = 1252
    __unicode_code_page: int = 1200
    __prop_value_alignment: int = 4
    __dictionary_prop_id: int = 0x00000000
    __code_page_prop_id: int = 0x00000001
    __min_user_prop_id: int = 0x00000002
    __max_user_prop_id: int = 0x7FFFFFFF
    __locale_prop_id: int = -0x80000000
    __behavior_prop_id: int = -0x7FFFFFFD

    FMTID_SummaryInfo: str = "F29F85E0-4FF9-1068-AB91-08002B27B3D9"
    FMTID_DocSummaryInfo: str = "D5CDD502-2E9C-101B-9397-08002B2CF9AE"
    FMTID_UserDefined: str = "D5CDD505-2E9C-101B-9397-08002B2CF9AE"
    InvalidPropertyType: str = "00000000-0000-0000-0000-000000000000"

    @overload
    def __init__(self, fmtId: str, /) -> None: ...
    @overload
    def __init__(self, fmtId: str, codePage: int, /) -> None: ...
    @overload
    def __init__(self, fmtId: str, reader: BinaryReader, /) -> None: ...
    def __init__(self, fmtId: str, codePage: int | BinaryReader = ..., /) -> None:
        self.__fmt_id: str = fmtId
        self.__properties: PropertyCollection = PropertyCollection()
        self.__code_page: int = 0

        if isinstance(codePage, BinaryReader):
            reader = codePage
            section_start = reader.base_stream.tell()

            # Read property section header. Ignore size.
            reader.read_int_32()
            count = reader.read_int_32()

            # Read property ids and offsets.
            prop_id_offsets: list[PropIdOffset] = []
            for i in range(count):
                prop_id_offsets.append(PropIdOffset(reader))

            # Read optional code page indicator for non-Unicode strings.
            self.__code_page = PropertySetSection.__default_code_page
            code_page_offset = PropertySetSection.get_prop_offset(
                prop_id_offsets, PropertySetSection.__code_page_prop_id)
            if code_page_offset != -1:
                reader.base_stream.seek(section_start + code_page_offset)
                prop_type = reader.read_int_32()
                reader.base_stream.seek(section_start + code_page_offset)
                v = PropertySetSection.read_prop_value(reader, 0)
                # Only a VT_I2 value is a short; it is masked to 16 bits.
                if prop_type == 2 and v is not None:
                    self.__code_page = v & 0xFFFF

            # Read optional property names.
            prop_names: dict[int, str] = {}
            prop_names_offset = PropertySetSection.get_prop_offset(
                prop_id_offsets, PropertySetSection.__dictionary_prop_id)
            if prop_names_offset != -1:
                reader.base_stream.seek(section_start + prop_names_offset)
                try:
                    PropertySetSection.read_prop_names(reader, prop_names, self.__code_page)
                except Exception:
                    prop_names.clear()

            # Read property values.
            for i in range(len(prop_id_offsets)):
                prop_id_offset = prop_id_offsets[i]

                # Ignore all system properties.
                long_prop_id = prop_id_offset.Id & 0xFFFFFFF
                if (long_prop_id < PropertySetSection.__min_user_prop_id
                        or long_prop_id > PropertySetSection.__max_user_prop_id):
                    continue

                # Property offset is from the section start.
                reader.base_stream.seek(section_start + prop_id_offset.Offset)
                prop_value = PropertySetSection.read_prop_value(reader, self.__code_page)
                if prop_value is not None:
                    prop_name = get_value_or_null(prop_names, prop_id_offset.Id)
                    self.__properties.add(Property(prop_id_offset.Id, prop_name, prop_value))
            return

        if codePage is Ellipsis:
            return

        if codePage <= 0:
            raise ArgumentOutOfRangeException("codePage")

        self.__code_page = codePage

    @property
    def fmt_id(self) -> str:
        return self.__fmt_id

    @staticmethod
    def get_prop_offset(propIdOffsets: list[PropIdOffset], propId: int) -> int:
        for i in range(len(propIdOffsets)):
            prop_id_offset = propIdOffsets[i]
            if prop_id_offset.Id == propId:
                return prop_id_offset.Offset
        return -1

    @property
    def properties(self) -> PropertyCollection:
        return self.__properties

    @staticmethod
    def read_heading_pairs(reader: BinaryReader, codePage: int) -> list[object]:
        # This code presumes this property is HeadingPairs.
        item_count = reader.read_int_32()
        result: list[object] = [None] * item_count
        for i in range(item_count):
            result[i] = PropertySetSection.read_prop_value(reader, codePage)

        # Perform quick validation.
        is_valid = True
        for i in range(len(result)):
            o = result[i]
            if is_odd(i):
                is_valid = is_valid and (type(o) is int and o > 0)
            else:
                is_valid = is_valid and isinstance(o, str)

        return result if is_valid else None

    @staticmethod
    def read_lpstr(reader: BinaryReader, codePage: int) -> str:
        # For an LPSTR a count of BYTES that includes a terminating zero is stored.
        byte_count = reader.read_int_32()

        if not has_enough_bytes_to_read(reader, byte_count):
            # Stop reading if beyond of stream and return empty string.
            byte_count = 0

        data = reader.read_bytes(byte_count)
        s = Encoding.get_encoding(codePage).get_string(data, 0, byte_count)

        # Strip all trailing terminating zeros.
        s = s.rstrip("\x00")

        return s

    @staticmethod
    def read_lpwstr(reader: BinaryReader) -> str:
        # For LPWSTR a count of CHARS is stored. Multiply it to get the number of bytes.
        byte_count = reader.read_int_32() * 2
        data = reader.read_bytes(byte_count)
        result = Encoding.unicode.get_string(data, 0, byte_count - 2)

        # Trim the extra terminator that MS Word may add.
        if has_chars(result):
            result = result.rstrip("\x00")

        return result

    @staticmethod
    def read_prop_names(reader: BinaryReader, propNames: dict[int, str], codePage: int) -> None:
        count = reader.read_int_32()

        for i in range(count):
            # Resilience against truncated stream.
            if not has_enough_bytes_to_read(reader, 4):
                break

            prop_id = reader.read_int_32()
            prop_name = PropertySetSection.read_string(reader, codePage)

            # Stop reading in case of error.
            if not has_chars(prop_name):
                break

            if prop_id in propNames:
                raise ArgumentException("An item with the same key has already been added.")
            propNames[prop_id] = prop_name

    @staticmethod
    def read_prop_value(reader: BinaryReader, codePage: int) -> object:
        # VarEnum values: VT_BSTR 8, VT_LPSTR 30, VT_LPWSTR 31, VT_FILETIME 64,
        # VT_UI4 19, VT_I4 3, VT_I2 2, VT_BOOL 11, VT_R8 5, VT_BLOB 65,
        # VT_VECTOR 0x1000, VT_VARIANT 12.
        prop_type = reader.read_int_32()

        if prop_type == 8:  # VT_BSTR
            return PropertySetSection.InvalidPropertyType

        if prop_type == 30:  # VT_LPSTR
            return PropertySetSection.read_lpstr(reader, codePage)

        if prop_type == 31:  # VT_LPWSTR
            result = PropertySetSection.read_lpwstr(reader)
            # Property values of LPWSTR are padded to 32 bits.
            seek_to_next_page(reader.base_stream, PropertySetSection.__prop_value_alignment)
            return result

        if prop_type == 64:  # VT_FILETIME
            ticks = reader.read_int_64()

            # Date's boundaries check: "No date/time" is DateTime.MinValue.
            if ticks <= 0 or ticks > 3155378975999999999:
                return datetime.datetime.min

            # The time is stored in UTC in the file.
            return from_file_time_utc(ticks, "ticks")

        if prop_type == 19:  # VT_UI4
            return reader.read_u_int_32()

        if prop_type == 3:  # VT_I4
            return reader.read_int_32()

        if prop_type == 2:  # VT_I2
            return reader.read_int_16()

        if prop_type == 11:  # VT_BOOL
            return reader.read_int_16() != 0

        if prop_type == 5:  # VT_R8
            return reader.read_double()

        if prop_type == 65:  # VT_BLOB
            length = reader.read_int_32()
            data = reader.read_bytes(length)
            return data

        if prop_type == 0x100C:  # VT_VECTOR | VT_VARIANT
            return PropertySetSection.read_heading_pairs(reader, codePage)

        if prop_type == 0x101E:  # VT_VECTOR | VT_LPSTR
            # TitlesOfParts are stored as ASCII strings even under the Unicode code page.
            real_code_page = (codePage if codePage != PropertySetSection.__unicode_code_page
                              else PropertySetSection.__default_code_page)
            return PropertySetSection.read_titles_of_parts(reader, real_code_page)

        if prop_type == 0x101F:  # VT_VECTOR | VT_LPWSTR
            return PropertySetSection.read_titles_of_parts(reader, codePage)

        # VT_CF (thumbnail) and other types are not supported.
        return None

    @staticmethod
    def read_string(reader: BinaryReader, codePage: int) -> str:
        if codePage == PropertySetSection.__unicode_code_page:
            # When code page is Unicode, LPWSTR strings are padded to 32 bits.
            result = PropertySetSection.read_lpwstr(reader)
            seek_to_next_page(reader.base_stream, PropertySetSection.__prop_value_alignment)
        else:
            result = PropertySetSection.read_lpstr(reader, codePage)
        return result

    @staticmethod
    def read_titles_of_parts(reader: BinaryReader, codePage: int) -> list[str]:
        # TitlesOfParts as per the MSDN spec. Related to HeadingPairs.
        count = reader.read_int_32()
        result: list[str] = []
        for i in range(count):
            result.append(PropertySetSection.read_string(reader, codePage))
        return result