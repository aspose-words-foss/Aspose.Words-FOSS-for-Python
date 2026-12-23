from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class VbaRecordReader:
    def __init__(self, binaryReader: BinaryReader) -> None:
        self.__reader: BinaryReader = binaryReader
        self.__encoding: Encoding = None

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @encoding.setter
    def encoding(self, value: Encoding) -> None:
        self.__encoding = value

    def peek_id(self) -> int:
        id_ = self.__reader.read_u_int_16()
        stream = self.__reader.base_stream
        stream.seek(stream.tell() - 2)
        return id_

    def read_bytes(self, count: int) -> list[int]:
        return self.__reader.read_bytes(count)

    def read_int_16(self) -> int:
        return self.__reader.read_int_16()

    def read_int_16_record(self, id: int) -> int:
        read_id = self.__reader.read_u_int_16()
        size = self.__reader.read_int_32()
        return self.__reader.read_int_16()

    def read_int_32(self) -> int:
        return self.__reader.read_int_32()

    def read_int_32_record(self, id: int) -> int:
        read_id = self.__reader.read_u_int_16()
        size = self.__reader.read_int_32()
        return self.__reader.read_int_32()

    @overload
    def read_string(self) -> str: ...
    @overload
    def read_string(self, encoding: Encoding, /) -> str: ...
    def read_string(self, encoding: Encoding = ..., /) -> str:
        if encoding is Ellipsis:
            encoding = self.__encoding
        size = self.__reader.read_int_32()
        data = self.__reader.read_bytes(size)
        return encoding.get_string(data)

    @overload
    def read_string_record(self, id: int, /) -> str: ...
    @overload
    def read_string_record(self, id: int, encoding: Encoding, /) -> str: ...
    def read_string_record(self, id: int, encoding: Encoding = ..., /) -> str:
        if encoding is Ellipsis:
            encoding = self.__encoding
        read_id = self.__reader.read_u_int_16()
        return self.read_string(encoding)

    def read_string_record_optional(self, id: int, encoding: Encoding) -> str:
        if self.peek_id() == id:
            return self.read_string_record(id, encoding)
        return ""

    def read_string_records(self, id: int, idUnicode: int) -> str:
        record = self.read_string_record(id, self.__encoding)
        record_unicode = self.read_string_record_optional(idUnicode, Encoding.unicode)
        return record if not record_unicode else record_unicode

    def read_u_int_16(self) -> int:
        return self.__reader.read_u_int_16()

    def read_u_int_32(self) -> int:
        return self.__reader.read_u_int_32()

    def read_version_record(self, id: int) -> None:
        read_id = self.__reader.read_u_int_16()
        reserved = self.__reader.read_int_32()
