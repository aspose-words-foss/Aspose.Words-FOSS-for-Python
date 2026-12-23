from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding


class VbaRecordWriter:
    def __init__(self, binaryWriter: BinaryWriter, encoding: Encoding) -> None:
        self.__writer: BinaryWriter = binaryWriter
        self.__encoding: Encoding = encoding

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    def write_bytes(self, bytes: list[int]) -> None:
        self.__writer.write_bytes(bytes)

    def write_int_16(self, value: int) -> None:
        self.__writer.write_int_16(value)

    def write_int_16_record(self, id: int, value: int) -> None:
        self.__writer.write_u_int_16(id)
        size = 2
        self.__writer.write_int_32(size)
        self.__writer.write_int_16(value)

    def write_int_32(self, value: int) -> None:
        self.__writer.write_int_32(value)

    def write_int_32_record(self, id: int, value: int) -> None:
        self.__writer.write_u_int_16(id)
        size = 4
        self.__writer.write_int_32(size)
        self.__writer.write_int_32(value)

    @overload
    def write_string(self, encoding: Encoding, value: str, /) -> None: ...
    @overload
    def write_string(self, value: str, /) -> None: ...
    def write_string(self, encoding: Encoding | str, value: str = ..., /) -> None:
        if value is ...:
            value = encoding
            encoding = self.__encoding
        data = encoding.get_bytes(value) if value is not None else []
        size = len(data)
        self.__writer.write_int_32(size)
        self.__writer.write_bytes(data)

    @overload
    def write_string_record(self, id: int, encoding: Encoding, value: str, /) -> None: ...
    @overload
    def write_string_record(self, id: int, value: str, /) -> None: ...
    def write_string_record(self, id: int, encoding: Encoding | str, value: str = ..., /) -> None:
        if value is ...:
            value = encoding
            encoding = self.__encoding
        self.__writer.write_u_int_16(id)
        self.write_string(encoding, value)

    def write_u_int_16(self, value: int) -> None:
        self.__writer.write_u_int_16(value)

    def write_u_int_32(self, value: int) -> None:
        self.__writer.write_u_int_32(value)