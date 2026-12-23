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


class VbaReferenceRegistered(VbaReference):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__lib_id: str = None

    @property
    def lib_id(self) -> str:
        return self.__lib_id

    def read_core(self, reader: VbaRecordReader) -> None:
        reader.read_int_32()  # ignored
        self.__lib_id = reader.read_string()  # libId
        reader.read_int_32()  # reserved1
        reader.read_int_16()  # reserved2

    @property
    def type_(self) -> VbaReferenceType:
        return VbaReferenceType.Registered

    def write(self, writer: VbaRecordWriter) -> None:
        self.write_names(writer)

        writer.write_u_int_16(int(self.type_) & 0xFFFF)

        lib_id_bytes = writer.encoding.get_bytes(self.lib_id)
        total_size = len(lib_id_bytes) + 10
        writer.write_int_32(total_size)
        writer.write_string(self.lib_id)
        writer.write_int_32(0)
        writer.write_int_16(0)  # casting added for Java