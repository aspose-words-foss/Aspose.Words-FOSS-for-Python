from __future__ import annotations
import typing
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from dotnet.encoding import streams
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject


def _path_file_name_without_extension(path: str) -> str:
    # Path.GetFileNameWithoutExtension: the last path segment up to its last '.'.
    file_name = path.rsplit("/", 1)[-1]
    dot = file_name.rfind(".")
    return file_name if dot < 0 else file_name[:dot]


class OoxmlObject(IEmbeddedObject):
    @overload
    def __init__(self, stream: typing.IO[bytes], contentType: str, name: str, clsid: str, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], contentType: str, partName: str, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], contentType: str, name: str, clsid: str = ..., /) -> None:
        if clsid is ...:
            # internal OoxmlObject(Stream stream, string contentType, string partName)
            self.__id = UniqueIdManager.generate_integer()
            self.__stream = stream
            self.__content_type = contentType
            self.__name = None
            self.__clsid = "00000000-0000-0000-0000-000000000000"
            self.__part_name = name
        else:
            # internal OoxmlObject(Stream stream, string contentType, string name, Guid clsid)
            OoxmlObject.__init__(self, stream, contentType, "")
            self.__name = name
            self.__clsid = clsid

    @property
    def clsid_internal(self) -> str:
        return self.__clsid

    @property
    def content_type(self) -> str:
        return self.__content_type

    def get_extension_for_user(self, progId: str) -> str:
        return docxenum.content_type_to_extension(self.content_type)

    def get_file_name_for_user(self) -> str:
        # WORDSNET-24632 Return file name from the package part.
        return _path_file_name_without_extension(self.__part_name)

    def get_name(self) -> str:
        return self.__name

    def get_ole_object(self) -> 'OleObject':
        return None

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def is_empty(self) -> bool:
        return streams.length(self.stream) == 0

    @property
    def is_forms_2_ole_control_internal(self) -> bool:
        from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
        return OleControl.is_forms_2_ole_clsid(self.clsid_internal)

    def save_for_user(self, dstStream: typing.IO[bytes], attrSource: IShapeAttrSource) -> None:
        from aspose.words_foss.rw.ole import oleutil

        needs_unhide = (
            (self.content_type == docxcontenttype.Xlsx) or
            (self.content_type == docxcontenttype.Xlsm) or
            (self.content_type == docxcontenttype.Xltx) or
            (self.content_type == docxcontenttype.Xltm)
        )

        # WORDSNET-14899 Skip unhiding of a workbook when "DrawAspect" attribute has "Content" value.
        needs_unhide &= bool(attrSource.fetch_shape_attr(shapeattr.OleIcon))

        # Unhide workbook if needed and copy to destination stream.
        if needs_unhide:
            oleutil.unhide_ooxml_excel_workbook(self.stream, dstStream)
        else:
            self.stream.seek(0)
            streamutil.copy_stream(self.stream, dstStream)

    @property
    def stream(self) -> typing.IO[bytes]:
        return self.__stream