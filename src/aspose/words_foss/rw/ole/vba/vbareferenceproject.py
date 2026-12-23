from __future__ import annotations
from aspose.words_foss.rw.ole.vba.vbareference import VbaReference
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
    from aspose.words_foss.rw.ole.vba.vbareferencetype import VbaReferenceType
else:
    VbaReferenceType = _lazy_import(globals(), 'VbaReferenceType', 'aspose.words_foss.rw.ole.vba.vbareferencetype', 'VbaReferenceType')


class VbaReferenceProject(VbaReference):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__lib_id_absolute = None
        self.__lib_id_relative = None
        self.__major_version = 0
        self.__minor_version = 0

    @property
    def lib_id(self) -> str:
        return self.__lib_id_absolute

    @property
    def lib_id_absolute(self) -> str:
        return self.__lib_id_absolute

    @lib_id_absolute.setter
    def lib_id_absolute(self, value: str) -> None:
        self.__lib_id_absolute = value

    @property
    def lib_id_relative(self) -> str:
        return self.__lib_id_relative

    @lib_id_relative.setter
    def lib_id_relative(self, value: str) -> None:
        self.__lib_id_relative = value

    @property
    def major_version(self) -> int:
        return self.__major_version

    @major_version.setter
    def major_version(self, value: int) -> None:
        self.__major_version = value

    @property
    def minor_version(self) -> int:
        return self.__minor_version

    @minor_version.setter
    def minor_version(self, value: int) -> None:
        self.__minor_version = value

    def read_core(self, reader: VbaRecordReader) -> None:
        reader.read_int_32()  # ignored
        self.__lib_id_absolute = reader.read_string()
        self.__lib_id_relative = reader.read_string()
        self.__major_version = reader.read_u_int_32()
        self.__minor_version = reader.read_u_int_16()

    @property
    def type_(self) -> VbaReferenceType:
        return VbaReferenceType.Project

    def write(self, writer: VbaRecordWriter) -> None:
        self.write_names(writer)

        writer.write_u_int_16(int(self.type_) & 0xFFFF)

        lib_id_absolute_bytes = writer.encoding.get_bytes(self.__lib_id_absolute)
        lib_id_relative_bytes = writer.encoding.get_bytes(self.__lib_id_relative)
        total_size = len(lib_id_absolute_bytes) + len(lib_id_relative_bytes) + 14
        writer.write_int_32(total_size)
        writer.write_string(self.__lib_id_absolute)
        writer.write_string(self.__lib_id_relative)
        writer.write_u_int_32(self.__major_version)
        writer.write_u_int_16(self.__minor_version)