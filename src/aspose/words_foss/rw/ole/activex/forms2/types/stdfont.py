from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class StdFont:
    Guid: str = "0be35203-8f91-11ce-9de3-00aa004bb851"

    def __init__(self) -> None:
        self.__version: int = 0
        self.__charset: int = 0
        self.__flags: int = 0
        self.__weight: int = 0
        self.__height: int = 0
        self.__font_face: str = None  # C# null until read

    @staticmethod
    def has_default_value(pr: Forms2Pr) -> bool:
        return pr.is_default_value(forms2attr.Font)

    # The C# instance Read is private and only called from the static Read,
    # so it is the helper __read; a @staticmethod cannot receive the instance.
    @overload
    @staticmethod
    def read(reader: BinaryReader, pr: Forms2Pr, /) -> None: ...
    @overload
    @staticmethod
    def read(self, reader: BinaryReader, /) -> None: ...
    @staticmethod
    def read(reader: BinaryReader, pr: Forms2Pr = ..., /) -> None:
        font = StdFont()
        font.__read(reader)
        pr.set_attr(forms2attr.Font, font)

    def __read(self, reader: BinaryReader) -> None:
        self.__version = reader.read_byte()
        self.__charset = reader.read_int_16()
        self.__flags = reader.read_byte()
        self.__weight = reader.read_int_16()
        self.__height = reader.read_u_int_32()

        font_face_len = reader.read_byte()
        font_face_bytes = reader.read_bytes(font_face_len)
        self.__font_face = Encoding.ASCII.get_string(font_face_bytes)

    def write(self, writer: BinaryWriter) -> None:
        writer.write_byte(self.__version)
        writer.write_int_16(self.__charset)
        writer.write_byte(self.__flags)
        writer.write_int_16(self.__weight)
        writer.write_u_int_32(self.__height)

        font_face_bytes = Encoding.ASCII.get_bytes(self.__font_face)
        writer.write_byte(len(font_face_bytes) & 0xFF)
        writer.write_bytes(font_face_bytes)