from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba import vbarecord
    from dotnet.encoding import Encoding
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
    from aspose.words_foss.rw.ole.vba.vbareferencetype import VbaReferenceType
else:
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    VbaReferenceType = _lazy_import(globals(), 'VbaReferenceType', 'aspose.words_foss.rw.ole.vba.vbareferencetype', 'VbaReferenceType')


class VbaReference:
    def __init__(self, name: str) -> None:
        self.__name: str = name

    def __str__(self) -> str:
        return self.to_string()

    def clone(self) -> VbaReference:
        return copy.copy(self)

    @staticmethod
    def create(type: VbaReferenceType, name: str) -> VbaReference:
        from aspose.words_foss.rw.ole.vba.vbareferencecontrol import VbaReferenceControl
        from aspose.words_foss.rw.ole.vba.vbareferenceoriginal import VbaReferenceOriginal
        from aspose.words_foss.rw.ole.vba.vbareferenceproject import VbaReferenceProject
        from aspose.words_foss.rw.ole.vba.vbareferenceregistered import VbaReferenceRegistered

        if type == VbaReferenceType.Registered:
            return VbaReferenceRegistered(name)
        if type == VbaReferenceType.Project:
            return VbaReferenceProject(name)
        if type == VbaReferenceType.Original:
            return VbaReferenceOriginal(name)
        if type == VbaReferenceType.Control:
            return VbaReferenceControl(name)
        raise ArgumentOutOfRangeException(
            f"Unexpected VBA reference type: {type.name}"
        )

    @property
    def lib_id(self) -> str:
        raise NotImplementedError

    @property
    def name(self) -> str:
        return self.__name

    @staticmethod
    def read(reader: VbaRecordReader) -> VbaReference:
        name = reader.read_string_records(
            vbarecord.ReferenceName, vbarecord.ReferenceNameUnicode
        )
        reference_type = VbaReferenceType(reader.read_u_int_16())

        # Create concrete empty reference in accordance with read type.
        vba_reference = VbaReference.create(reference_type, name)

        # Populate reference with a related data from the reader.
        vba_reference.read_core(reader)

        return vba_reference

    def read_core(self, reader: VbaRecordReader) -> None:
        raise NotImplementedError

    def to_string(self) -> str:
        name = self.name
        lib_id = self.lib_id
        name_text = '' if name is None else name
        lib_id_text = '' if lib_id is None else lib_id
        return f"{name_text}: {lib_id_text}"

    @property
    def type_(self) -> VbaReferenceType:
        raise NotImplementedError

    def write(self, writer: VbaRecordWriter) -> None:
        raise NotImplementedError

    def write_names(self, writer: VbaRecordWriter) -> None:
        writer.write_string_record(vbarecord.ReferenceName, self.name)
        writer.write_string_record(
            vbarecord.ReferenceNameUnicode, Encoding.unicode, self.name
        )

    type = type_
