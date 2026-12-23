from __future__ import annotations
from aspose.words_foss.rw.ole.vba.vbareferencecontrol import VbaReferenceControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba import vbarecord
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
    from aspose.words_foss.rw.ole.vba.vbareferencetype import VbaReferenceType
else:
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    VbaReferenceType = _lazy_import(globals(), 'VbaReferenceType', 'aspose.words_foss.rw.ole.vba.vbareferencetype', 'VbaReferenceType')


class VbaReferenceOriginal(VbaReferenceControl):
    def __init__(self, name: str) -> None:
        self.__lib_id_original = None
        super().__init__(name)

    @property
    def lib_id(self) -> str:
        return self.__lib_id_original

    @property
    def lib_id_original(self) -> str:
        return self.__lib_id_original

    @lib_id_original.setter
    def lib_id_original(self, value: str) -> None:
        self.__lib_id_original = value

    def read_core(self, reader: VbaRecordReader) -> None:
        self.__lib_id_original = reader.read_string()
        if reader.peek_id() == vbarecord.ReferenceControlId:
            reader.read_u_int_16()
            super().read_core(reader)

    @property
    def type_(self) -> VbaReferenceType:
        return VbaReferenceType.Original

    def write(self, writer: VbaRecordWriter) -> None:
        self.write_names(writer)
        writer.write_u_int_16(int(self.type_) & 0xFFFF)
        writer.write_string(self.__lib_id_original)
        if stringutil.has_chars(self.name_extended):
            writer.write_u_int_16(vbarecord.ReferenceControlId)
            self.write_type_libraries(writer)