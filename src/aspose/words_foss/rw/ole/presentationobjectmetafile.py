from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.ole.presentationobject import PresentationObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')


class PresentationObjectMetafile(PresentationObject):
    __reserved_length: int = 8

    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    @overload
    def __init__(self, metafileData: list[int], /) -> None: ...
    def __init__(self, reader: BinaryReader | list[int], /) -> None:
        if isinstance(reader, BinaryReader):
            self.__width: int = reader.read_int_32()
            self.__height: int = reader.read_int_32()

            data_size = reader.read_int_32()

            # already read 'reserved'

            self.__metafile_data: list[int] = reader.read_bytes(data_size - self.__reserved_length)
        else:
            self.__width = 0
            self.__height = 0
            self.__metafile_data = reader

    @property
    def height(self) -> int:
        return self.__height

    @property
    def metafile_data(self) -> list[int]:
        return self.__metafile_data

    @property
    def width(self) -> int:
        return self.__width

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(oleutil.OleVersion)
        writer.write_int_32(0x05)
        oleutil.write_length_prefixed_ansi_string(writer, "METAFILEPICT")

        writer.write_int_32(0x00)  # Width
        writer.write_int_32(0x00)  # Height

        writer.write_int_32(len(self.__metafile_data) + self.__reserved_length)
        # Reserved.
        writer.write_int_32(0x00)
        writer.write_int_32(0x00)

        writer.write_bytes(self.__metafile_data)