from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.ole.ole2.ole10nativestream import Ole10NativeStream
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    Ole10NativeStream = _lazy_import(globals(), 'Ole10NativeStream', 'aspose.words_foss.rw.ole.ole2.ole10nativestream', 'Ole10NativeStream')


class OlePackage:
    DefaultCodePage: int = 1251

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, oleObject: OleObject, /) -> None: ...

    def __init__(self, oleObject: OleObject = ..., /) -> None:
        self.TempFileName: str = None
        self.Data: list[int] = None
        self.__file_name: str = None
        self.__display_name: str = None
        self.__ole_object: OleObject = None if oleObject is ... else oleObject

    @property
    def display_name(self) -> str:
        return self.__display_name

    @display_name.setter
    def display_name(self, value: str) -> None:
        if value is None:
            value = ""
        if value != self.__display_name:
            self.__display_name = value
            self.update_ole_object_data()

    @property
    def file_name(self) -> str:
        return self.__file_name

    @file_name.setter
    def file_name(self, value: str) -> None:
        if value is None:
            value = ""
        if value != self.__file_name:
            self.__file_name = value
            self.TempFileName = self.__file_name
            self.update_ole_object_data()

    @property
    def is_link(self) -> bool:
        return self.Data is None

    def read(self, reader: BinaryReader) -> None:
        header1 = reader.read_u_int_16()
        if header1 != 0x0002:
            return

        self.__display_name = self.read_null_terminated_string(reader)
        self.__file_name = self.read_null_terminated_string(reader)

        # There should be 2bytes of 0.
        reader.read_u_int_16()  # int zero =

        # Read second header, should be 03 00 or 01 00 (have no idea what does this header mean).
        header2 = reader.read_u_int_16()

        # WORDSNET-10087 Ole10NativeStream ends with filename2 if header2 is 0x0001, so there is no content.
        if header2 == 0x0001:
            # read 2 more bytes, which should be 01 00
            reader.read_u_int_16()  # int bytes0001 =

            # Read file name 2.
            # I think it is ok to read it as a null-terminated string, instead of using the preceding length.
            self.TempFileName = self.read_null_terminated_string(reader)

            self.Data = None
        elif header2 == 0x0003:
            # Read length of the filename that goes next.
            reader.read_int_32()  # int filenameLength =

            # Read file name 2.
            # I think it is ok to read it as a null-terminated string, instead of using the preceding length.
            self.TempFileName = self.read_null_terminated_string(reader)

            # Read file length.
            data_length = reader.read_int_32()
            self.Data = reader.read_bytes(data_length)
        else:
            # If we read unknown header, stop reading and write nothing into the output stream.
            return

        # WORDSNET-20288 Try to read Unicode properties.
        self.read_unicode_properties(reader)

    @staticmethod
    def read_length_prefixed_unicode_string(reader: BinaryReader, len: int) -> str:
        # Limit to reasonable length.
        len = min(len, 0xFFFF)

        buffer = reader.read_bytes(len * 2)  # assume there is no 4bytes characters
        result = Encoding.unicode.get_string(buffer)
        return result

    @staticmethod
    def read_null_terminated_string(reader: BinaryReader) -> str:
        sb = StringBuilder()

        buffer: list[int] = [0]

        while True:
            reader.read(buffer, 0, 1)

            ch = Encoding.get_encoding(OlePackage.DefaultCodePage).get_chars(buffer)

            if ch[0] == "\0":
                break
            sb.append(ch[0])

        return sb.to_string()

    def read_unicode_properties(self, reader: BinaryReader) -> None:
        unicode_string = self.read_unicode_property(reader)
        self.TempFileName = unicode_string if stringutil.has_chars(unicode_string) else self.TempFileName

        unicode_string = self.read_unicode_property(reader)
        self.__display_name = unicode_string if stringutil.has_chars(unicode_string) else self.__display_name

        unicode_string = self.read_unicode_property(reader)
        self.__file_name = unicode_string if stringutil.has_chars(unicode_string) else self.__file_name

    @staticmethod
    def read_unicode_property(reader: BinaryReader) -> str:
        if streamutil.has_enough_bytes_to_read(reader, 4):
            length = reader.read_int_32()

            if length > 0:
                return OlePackage.read_length_prefixed_unicode_string(reader, length)

        return ""

    def update_ole_object_data(self) -> None:
        if self.__ole_object is not None:
            # Make OLE Package object.
            package_stream = MemoryStream()
            self.write(BinaryWriter(package_stream))

            ole10_native_stream = Ole10NativeStream()
            ole10_native_stream.native_data = package_stream.to_array()

            # Update parent MemoryStorage with new OLE1 Native stream.
            ole10_native_stream.write(self.__ole_object.data)

    def write(self, writer: BinaryWriter) -> None:
        # Header1
        writer.write_u_int_16(0x0002)

        self.write_null_terminated_string(writer, self.__display_name)
        self.write_null_terminated_string(writer, self.__file_name)

        writer.write_u_int_16(0x00)
        if self.Data is not None and len(self.Data) > 0:
            # Header 2
            writer.write_u_int_16(0x0003)

            # Here goes temporary file name that was used by Packager for unknown reason.
            writer.write_int_32(len(Encoding.unicode.get_bytes(self.TempFileName)) // 2 + 1)  # include terminating zero
            self.write_null_terminated_string(writer, self.TempFileName)

            writer.write_int_32(len(self.Data))
            writer.write_bytes(self.Data)

            # WORDSNET-20288 After 'reverse engineering' of the word files it was found was Word writes these values
            # in that order and by length prefixed unicode strings without terminating zero.
            # It's not documented, and may change in future.
            self.write_length_prefixed_unicode_string(writer, self.TempFileName)
            self.write_length_prefixed_unicode_string(writer, self.__display_name)
            self.write_length_prefixed_unicode_string(writer, self.__file_name)
        else:
            # Header 2
            writer.write_u_int_16(0x0001)

            # Here goes temporary file name that was used by Packager for unknown reason.
            writer.write_u_int_16(1)
            self.write_null_terminated_string(writer, self.TempFileName)

    @staticmethod
    def write_length_prefixed_unicode_string(writer: BinaryWriter, text: str) -> None:
        buffer = Encoding.unicode.get_bytes(text)
        writer.write_int_32(len(buffer) // 2)
        writer.write_bytes(buffer)

    @staticmethod
    def write_null_terminated_string(writer: BinaryWriter, text: str) -> None:
        writer.write_bytes(Encoding.get_encoding(OlePackage.DefaultCodePage).get_bytes(text))
        writer.write_byte(0)


from inspect import getattr_static as _static

OlePackage.__init__ = _api.keywords(_static(OlePackage, '__init__'), False, [[], ['oleObject']])
