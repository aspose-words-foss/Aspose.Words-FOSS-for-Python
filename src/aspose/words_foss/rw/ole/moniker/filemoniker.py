from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.rw.ole.moniker.monikerbase import MonikerBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.nrx.docbinaryreader import read_a_char
    from aspose.words_foss.model.nrx.docbinarywriter import write_ansi_string
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    read_a_char = _lazy_import(globals(), 'read_a_char', 'aspose.words_foss.model.nrx.docbinaryreader', 'read_a_char')
    write_ansi_string = _lazy_import(globals(), 'write_ansi_string', 'aspose.words_foss.model.nrx.docbinarywriter', 'write_ansi_string')


class FileMoniker(MonikerBase):
    def __init__(self) -> None:
        super().__init__()
        self.__ansi_path: str = None
        self.__unicode_path: str = None

    @property
    def ansi_path(self) -> str:
        return self.__ansi_path

    @property
    def cls_id(self) -> str:
        return self._file_moniker_cls_id

    @property
    def unicode_path(self) -> str:
        return self.__unicode_path

    @unicode_path.setter
    def unicode_path(self, value: str) -> None:
        self.__unicode_path = value

    def read(self, reader: BinaryReader) -> None:
        # cAnti
        reader.read_int_16()

        ansi_length = reader.read_int_32()
        self.__ansi_path = read_a_char(reader, ansi_length)

        # endServer
        reader.read_u_int_16()

        version_number = reader.read_u_int_16()

        # reserved1
        reader.read_bytes(16)

        # reserved2
        reader.read_bytes(4)

        cb_unicode_path_size = reader.read_int_32()

        if cb_unicode_path_size > 0:
            cb_unicode_path_bytes = reader.read_int_32()
            us_key_value = reader.read_int_16()

            unicode_path_bytes = reader.read_bytes(cb_unicode_path_bytes)

            self.__unicode_path = Encoding.unicode.get_string(unicode_path_bytes)

    def write(self, writer: BinaryWriter) -> None:
        # cAnti
        writer.write_int_16(0)

        # AnsiPath
        ansi_path = self.__ansi_path
        if stringutil.has_chars(ansi_path):
            units = sum(2 if ord(ch) > 0xFFFF else 1 for ch in ansi_path)
            writer.write_int_32(units + 1)
            write_ansi_string(writer, ansi_path, 1251, False)
        else:
            writer.write_int_32(0)

        # EndServer
        writer.write_u_int_16(0xFFFF)

        # VersionNumber
        writer.write_u_int_16(0xDEAD)

        # Reserved1
        writer.write_bytes([0] * 16)

        # Reserved2
        writer.write_bytes([0] * 4)

        unicode_path_bytes = Encoding.unicode.get_bytes(self.__unicode_path)

        # cbUnicodePathSize (cbUnicodePathBytes + usKeyValue)
        writer.write_int_32(len(unicode_path_bytes) + 6)

        # cbUnicodePathBytes
        writer.write_int_32(len(unicode_path_bytes))

        # usKeyValue
        writer.write_u_int_16(3)

        writer.write_bytes(unicode_path_bytes)