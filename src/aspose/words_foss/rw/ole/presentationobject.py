from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import InvalidOperationException
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class PresentationObject(ABC):

    @staticmethod
    def read(reader: BinaryReader) -> PresentationObject:
        from aspose.words_foss.rw.ole.presentationobjectempty import PresentationObjectEmpty
        from aspose.words_foss.rw.ole.presentationobjectmetafile import PresentationObjectMetafile

        if not streamutil.has_enough_bytes_to_read(reader, 8):
            # oleVersion + formatId
            return PresentationObjectEmpty()

        # Any arbitrary value.
        reader.read_int_32()  # int oleVersion
        format_id = reader.read_int_32()

        # Allowed values are 0x00 (ClassName is absent) and 0x05 (ClassName is present).
        if format_id == 0:
            # There is no PresentationData but PresentationObject itself is valid.
            return PresentationObjectEmpty()
        elif format_id != 0x05:
            # Invalid PresentationObject.
            raise InvalidOperationException(
                "Unexpected FormatID value, PresentationObject is corrupted."
            )

        class_name = oleutil.read_length_prefixed_ansi_string(reader)

        if class_name == "METAFILEPICT":
            return PresentationObjectMetafile(reader)
        # WARN. Presentation object of this type is not supported.
        return PresentationObjectEmpty()

    @abstractmethod
    def write(self, writer: BinaryWriter) -> None:
        raise NotImplementedError