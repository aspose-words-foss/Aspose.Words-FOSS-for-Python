from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole1object import Ole1Object
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.words_foss.rw.ole.objectheader import ObjectHeader
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole.presentationobject import PresentationObject
    from aspose.words_foss.rw.ole.presentationobjectempty import PresentationObjectEmpty
    from aspose.words_foss.rw.ole.presentationobjectmetafile import PresentationObjectMetafile
else:
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ObjectHeader = _lazy_import(globals(), 'ObjectHeader', 'aspose.words_foss.rw.ole.objectheader', 'ObjectHeader')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    PresentationObject = _lazy_import(globals(), 'PresentationObject', 'aspose.words_foss.rw.ole.presentationobject', 'PresentationObject')
    PresentationObjectEmpty = _lazy_import(globals(), 'PresentationObjectEmpty', 'aspose.words_foss.rw.ole.presentationobjectempty', 'PresentationObjectEmpty')
    PresentationObjectMetafile = _lazy_import(globals(), 'PresentationObjectMetafile', 'aspose.words_foss.rw.ole.presentationobjectmetafile', 'PresentationObjectMetafile')


class Ole1EmbeddedObject(Ole1Object):
    @overload
    def __init__(self, objectHeader: ObjectHeader, reader: BinaryReader, /) -> None: ...
    @overload
    def __init__(self, progId: str, embeddedData: MemoryStorage, metafileData: list[int], /) -> None: ...
    def __init__(self, objectHeader: ObjectHeader | str, reader: BinaryReader | MemoryStorage, metafileData: list[int] = ..., /) -> None:
        super().__init__()
        self.__native_data: list[int]
        self.__presentation_object: PresentationObject
        if isinstance(objectHeader, str):
            self._class_name = objectHeader
            fs = FileSystem(reader)
            ms = MemoryStream()
            fs.save(ms)
            self.__native_data = ms.to_array()
            # So far we support just Metafile Presentation object. Later we can add more objects if needed.
            if metafileData is not None:
                self.__presentation_object = PresentationObjectMetafile(metafileData)
            else:
                self.__presentation_object = PresentationObjectEmpty()
        else:
            self._class_name = objectHeader.class_name
            native_data_size = reader.read_u_int_32()
            # WORDSNET-18063 Resilience against invalid size.
            remaining = streams.length(reader.base_stream) - reader.base_stream.tell()
            native_data_size = min(native_data_size, remaining & 0xFFFFFFFF)
            self.__native_data = reader.read_bytes(((native_data_size + 2**31) & 0xFFFFFFFF) - 2**31)
            self.__presentation_object = PresentationObject.read(reader)

    @property
    def native_data(self) -> list[int]:
        return self.__native_data

    @property
    def object_type(self) -> OleObjectType:
        return OleObjectType.Embedded

    @property
    def presentation_object(self) -> PresentationObject:
        return self.__presentation_object

    def write(self, writer: BinaryWriter) -> None:
        object_header = ObjectHeader(OleObjectType.Embedded, self._class_name, "", "")
        object_header.write(writer)

        writer.write_int_32(len(self.__native_data))
        writer.write_bytes(self.__native_data)

        self.__presentation_object.write(writer)