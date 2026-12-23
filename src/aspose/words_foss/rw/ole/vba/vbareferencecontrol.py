from __future__ import annotations
from aspose.words_foss.rw.ole.vba.vbareference import VbaReference
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba import vbarecord
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
    from aspose.words_foss.rw.ole.vba.vbareferencetype import VbaReferenceType
else:
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')
    VbaReferenceType = _lazy_import(globals(), 'VbaReferenceType', 'aspose.words_foss.rw.ole.vba.vbareferencetype', 'VbaReferenceType')


class VbaReferenceControl(VbaReference):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__cookie = 0
        self.__lib_id_twiddled = None
        self.__lib_id_extended = None
        self.__name_extended = None
        self.__original_type_lib = None

    @property
    def cookie(self) -> int:
        return self.__cookie

    @cookie.setter
    def cookie(self, value: int) -> None:
        self.__cookie = value

    @property
    def lib_id(self) -> str:
        return self.lib_id_twiddled

    @property
    def lib_id_extended(self) -> str:
        return self.__lib_id_extended

    @lib_id_extended.setter
    def lib_id_extended(self, value: str) -> None:
        self.__lib_id_extended = value

    @property
    def lib_id_twiddled(self) -> str:
        return self.__lib_id_twiddled

    @lib_id_twiddled.setter
    def lib_id_twiddled(self, value: str) -> None:
        self.__lib_id_twiddled = value

    @property
    def name_extended(self) -> str:
        return self.__name_extended

    @name_extended.setter
    def name_extended(self, value: str) -> None:
        self.__name_extended = value

    @property
    def original_type_lib(self) -> list[int]:
        return self.__original_type_lib

    @original_type_lib.setter
    def original_type_lib(self, value: list[int]) -> None:
        self.__original_type_lib = value

    def read_core(self, reader: VbaRecordReader) -> None:
        reader.read_int_32()  # ignored
        self.lib_id_twiddled = reader.read_string()
        reader.read_int_32()  # reserved1
        reader.read_int_16()  # reserved2

        if reader.peek_id() == vbarecord.ReferenceName:
            self.name_extended = reader.read_string_records(
                vbarecord.ReferenceName, vbarecord.ReferenceNameUnicode)

        id = reader.read_int_16()
        reader.read_int_32()  # ignored
        self.lib_id_extended = reader.read_string()
        reader.read_int_32()  # reserved1
        reader.read_int_16()  # reserved2
        self.original_type_lib = reader.read_bytes(16)  # originalTypeLib
        self.cookie = reader.read_int_32()  # cookie

    @property
    def type_(self) -> VbaReferenceType:
        return VbaReferenceType.Control

    def write(self, writer: VbaRecordWriter) -> None:
        self.write_names(writer)

        writer.write_u_int_16(int(self.type_))
        self.write_type_libraries(writer)

    def write_type_libraries(self, writer: VbaRecordWriter) -> None:
        lib_id_twiddledbytes = writer.encoding.get_bytes(self.lib_id_twiddled)
        total_size = len(lib_id_twiddledbytes) + 10
        writer.write_int_32(total_size)
        writer.write_string(self.lib_id_twiddled)
        writer.write_int_32(0)
        writer.write_int_16(0)  # casting added for Java

        writer.write_u_int_16(vbarecord.ReferenceReserved)

        lib_id_extendedbytes = writer.encoding.get_bytes(self.lib_id_extended)
        total_size = len(lib_id_extendedbytes) + 30
        writer.write_int_32(total_size)
        writer.write_string(self.lib_id_extended)
        writer.write_int_32(0)
        writer.write_int_16(0)  # casting added for Java
        writer.write_bytes(self.original_type_lib)
        writer.write_int_32(self.cookie)