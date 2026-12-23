from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole1object import Ole1Object
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.objectheader import ObjectHeader
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole.oleutil import read_length_prefixed_ansi_string
    from aspose.words_foss.rw.ole.oleutil import write_length_prefixed_ansi_string
    from aspose.words_foss.rw.ole.presentationobject import PresentationObject
    from aspose.words_foss.rw.ole.presentationobjectempty import PresentationObjectEmpty
    from aspose.words_foss.rw.ole.presentationobjectmetafile import PresentationObjectMetafile
else:
    ObjectHeader = _lazy_import(globals(), 'ObjectHeader', 'aspose.words_foss.rw.ole.objectheader', 'ObjectHeader')
    OleFormat = _lazy_import(globals(), 'OleFormat', 'aspose.words_foss.model.drawing.ole.oleformat', 'OleFormat')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    read_length_prefixed_ansi_string = _lazy_import(globals(), 'read_length_prefixed_ansi_string', 'aspose.words_foss.rw.ole.oleutil', 'read_length_prefixed_ansi_string')
    write_length_prefixed_ansi_string = _lazy_import(globals(), 'write_length_prefixed_ansi_string', 'aspose.words_foss.rw.ole.oleutil', 'write_length_prefixed_ansi_string')
    PresentationObject = _lazy_import(globals(), 'PresentationObject', 'aspose.words_foss.rw.ole.presentationobject', 'PresentationObject')
    PresentationObjectEmpty = _lazy_import(globals(), 'PresentationObjectEmpty', 'aspose.words_foss.rw.ole.presentationobjectempty', 'PresentationObjectEmpty')
    PresentationObjectMetafile = _lazy_import(globals(), 'PresentationObjectMetafile', 'aspose.words_foss.rw.ole.presentationobjectmetafile', 'PresentationObjectMetafile')


class Ole1LinkedObject(Ole1Object):
    @overload
    def __init__(self, oleFormat: OleFormat, metafileData: list[int], /) -> None: ...
    @overload
    def __init__(self, objectHeader: ObjectHeader, reader: BinaryReader, /) -> None: ...
    def __init__(self, oleFormat: OleFormat | ObjectHeader, metafileData: list[int] | BinaryReader, /) -> None:
        super().__init__()
        if isinstance(oleFormat, OleFormat):
            self._class_name = oleFormat.prog_id
            self.__topic_name = oleFormat.source_full_name
            self.__item_name = oleFormat.source_item
            # mNetworkName is not assigned by this constructor: it stays null.
            self.__network_name = None
            self.__auto_update = oleFormat.auto_update
            self.__presentation_object = (
                PresentationObjectMetafile(metafileData)
                if metafileData is not None
                else PresentationObjectEmpty()
            )
        else:
            object_header = oleFormat
            reader = metafileData
            self._class_name = object_header.class_name
            self.__topic_name = object_header.topic_name
            self.__item_name = object_header.item_name

            self.__network_name = read_length_prefixed_ansi_string(reader)

            reserved = reader.read_int_32()

            link_update_options = reader.read_int_32()
            # There is something wrong with spec.
            # It defines that linkUpdateOptions is OLEUPDATE type which defined as:
            # OLEUPDATE_ALWAYS   = 1
            # OLEUPDATE_ONCALL   = 3
            # But values only seen is 0 and 2.
            self.__auto_update = link_update_options == 0x00

            self.__presentation_object = PresentationObject.read(reader)

    @property
    def auto_update(self) -> bool:
        return self.__auto_update

    @property
    def item_name(self) -> str:
        return self.__item_name

    @property
    def network_name(self) -> str:
        return self.__network_name

    @property
    def object_type(self) -> OleObjectType:
        return OleObjectType.Linked

    @property
    def presentation_object(self) -> PresentationObject:
        return self.__presentation_object

    @property
    def topic_name(self) -> str:
        return self.__topic_name

    def write(self, writer: BinaryWriter) -> None:
        object_header = ObjectHeader(OleObjectType.Linked, self._class_name, self.__topic_name, self.__item_name)
        object_header.write(writer)

        write_length_prefixed_ansi_string(writer, self.__network_name)
        # Reserved. Must be 0x00000000.
        writer.write_int_32(0x00)

        writer.write_int_32(0x00 if self.__auto_update else 0x02)

        self.__presentation_object.write(writer)