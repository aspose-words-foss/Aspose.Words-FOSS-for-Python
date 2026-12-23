from __future__ import annotations
from aspose.words_foss.rw.ole.presentationobject import PresentationObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from dotnet.encoding import BinaryWriter
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')


class PresentationObjectEmpty(PresentationObject):
    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(oleutil.OleVersion)

        # FormatId value 0x00 means no PresentationData.
        writer.write_int_32(0)