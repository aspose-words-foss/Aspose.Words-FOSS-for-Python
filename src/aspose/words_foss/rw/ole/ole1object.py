from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.ole.objectheader import ObjectHeader
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ObjectHeader = _lazy_import(globals(), 'ObjectHeader', 'aspose.words_foss.rw.ole.objectheader', 'ObjectHeader')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')


class Ole1Object(ABC):
    def __init__(self) -> None:
        self._class_name: str = None

    @property
    def class_name(self) -> str:
        return self._class_name

    @property
    @abstractmethod
    def object_type(self) -> OleObjectType:
        raise NotImplementedError

    @staticmethod
    def read(reader: BinaryReader) -> Ole1Object:
        from aspose.words_foss.rw.ole.ole1embeddedobject import Ole1EmbeddedObject
        from aspose.words_foss.rw.ole.ole1linkedobject import Ole1LinkedObject

        object_header = ObjectHeader.read(reader)

        # Invalid OLE object header, cancel further reading.
        if object_header is None:
            return None

        ole_object_type = object_header.ole_object_type
        if ole_object_type == OleObjectType.Linked:
            return Ole1LinkedObject(object_header, reader)
        if ole_object_type == OleObjectType.Embedded:
            return Ole1EmbeddedObject(object_header, reader)
        raise InvalidOperationException("Unexpected OleObjectType value.")

    @abstractmethod
    def write(self, writer: BinaryWriter) -> None:
        raise NotImplementedError