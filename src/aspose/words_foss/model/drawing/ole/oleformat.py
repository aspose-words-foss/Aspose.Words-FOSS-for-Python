from __future__ import annotations

import typing
import uuid
from typing import overload


from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.filesystem import FileSystem
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.rw.ole.ole2.objinfostream import ObjInfoStream
    from aspose.words_foss.rw.ole.ole2.ole10nativestream import Ole10NativeStream
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.model.drawing.ole.core.olelinktype import OleLinkType
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.drawing.ole.olepackage import OlePackage
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Forms2OleControl = _lazy_import(globals(), 'Forms2OleControl', 'aspose.words_foss.model.drawing.ole.forms2olecontrol', 'Forms2OleControl')
    ObjInfoStream = _lazy_import(globals(), 'ObjInfoStream', 'aspose.words_foss.rw.ole.ole2.objinfostream', 'ObjInfoStream')
    Ole10NativeStream = _lazy_import(globals(), 'Ole10NativeStream', 'aspose.words_foss.rw.ole.ole2.ole10nativestream', 'Ole10NativeStream')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleLinkType = _lazy_import(globals(), 'OleLinkType', 'aspose.words_foss.model.drawing.ole.core.olelinktype', 'OleLinkType')
    OleObject = _lazy_import(globals(), 'OleObject', 'aspose.words_foss.model.drawing.ole.core.oleobject', 'OleObject')
    OlePackage = _lazy_import(globals(), 'OlePackage', 'aspose.words_foss.model.drawing.ole.olepackage', 'OlePackage')
    OleRegistryInfo = _lazy_import(globals(), 'OleRegistryInfo', 'aspose.words_foss.rw.ole.oleregistryinfo', 'OleRegistryInfo')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class OleFormat:
    def __init__(self, parent: IShapeAttrSource) -> None:
        self.__parent: IShapeAttrSource = parent
        self.__ole_package_cache: OlePackage | None = None

    @property
    def auto_update(self) -> bool:
        return bool(self.fetch_attr(shapeattr.OleAutoUpdate))

    @auto_update.setter
    def auto_update(self, value: bool) -> None:
        self.set_attr(shapeattr.OleAutoUpdate, value)

    @property
    def clsid(self) -> str:
        embedded_object = self.embedded_object
        if embedded_object is not None:
            return str(uuid.UUID(embedded_object.clsid_internal))
        return "00000000-0000-0000-0000-000000000000"

    @property
    def embedded_object(self) -> IEmbeddedObject:
        return self.fetch_attr(shapeattr.OleObject)

    @embedded_object.setter
    def embedded_object(self, value: IEmbeddedObject) -> None:
        self.set_attr_if_not_default(shapeattr.OleObject, value)

        # WORDSNET-15616 Need to rebuild OlePackage after changing EmbeddedObject.
        self.__ole_package_cache = None

        # We need to update the boolean OleIcon (DrawAspect) by getting data from the OLE object if possible
        # because it seems to be the most reliable source of this information.
        self.update_draw_aspect_from_ole_object()

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_shape_attr(key)

    @property
    def format_update_type(self) -> int:
        return int(self.fetch_attr(shapeattr.OleFormatUpdateType))

    @format_update_type.setter
    def format_update_type(self, value: int) -> None:
        self.set_attr(shapeattr.OleFormatUpdateType, value)

    def get_ole_entry(self, oleEntryName: str) -> MemoryStream:
        if self.ole_object is not None:
            return self.ole_object.data.get_stream_safe(oleEntryName)
        return None

    def get_raw_data(self) -> list[int]:
        if self.ole_object is not None:
            fs = FileSystem(self.ole_object.data)
            raw = MemoryStream()
            fs.save(raw)

            return raw.to_array()

        if self.ooxml_object is not None:
            length = streams.length(self.ooxml_object.stream)
            capacity = ((length + 2**31) & 0xFFFFFFFF) - 2**31
            raw = MemoryStream(capacity)
            streamutil.copy_stream(self.ooxml_object.stream, raw)

            return raw.to_array()

        return None

    @property
    def icon_caption(self) -> str:
        # FOSS simplified.

        if self.ole_icon:
            # AM. Have seen JPEG image inserted as OLE object so we can not parse icon label from it.
            # Try to get name from Object Packager data if it's possible.
            ole_object = self.ole_object
            if ole_object is not None and ole_object.is_ole_1:
                return ole_object.get_original_file_name_from_ole_1()

        return ""

    @property
    def is_link(self) -> bool:
        return stringutil.has_chars(self.source_full_name)

    @property
    def is_link_no_data(self) -> bool:
        return self.is_link and self.embedded_object is None

    @property
    def is_locked(self) -> bool:
        return bool(self.fetch_attr(shapeattr.OleLocked))

    @is_locked.setter
    def is_locked(self, value: bool) -> None:
        self.set_attr(shapeattr.OleLocked, value)

    @property
    def need_embedded_part(self) -> bool:
        return (not self.is_link) or (self.ole_package is not None)

    @property
    def ole_control(self) -> OleControl:
        embedded_object = self.embedded_object
        ole_control = embedded_object if isinstance(embedded_object, OleControl) else None
        if ole_control is not None:
            return ole_control

        # Ole control can be unparsed OleObject. Try to parse it here.
        ole_object = embedded_object if isinstance(embedded_object, OleObject) else None
        if ole_object is not None:
            ole_control = OleControl.create(ole_object.data)

            # If OleObject was successfully parsed, then we need to update shape with the new parsed control.
            if ole_control is not None:
                self.set_attr(shapeattr.OleObject, ole_control)

            return ole_control

        return None

    @property
    def ole_icon(self) -> bool:
        return bool(self.fetch_attr(shapeattr.OleIcon))

    @property
    def ole_link_type(self) -> OleLinkType:
        return OleLinkType(self.fetch_attr(shapeattr.OleLinkType))

    @ole_link_type.setter
    def ole_link_type(self, value: OleLinkType) -> None:
        self.set_attr(shapeattr.OleLinkType, value)

    @property
    def ole_object(self) -> OleObject:
        embedded_object = self.embedded_object
        return embedded_object if isinstance(embedded_object, OleObject) else None

    @property
    def ole_package(self) -> OlePackage:
        if self.__ole_package_cache is None:
            # WORDSNET-15758 System.InvalidCastException is thrown while loading DOC file.
            # Here EmbeddedObject may be OoxmlObject if OLE object isn't structured.
            if self.prog_id == OleRegistryInfo.get_ole_package().ProgId and isinstance(self.embedded_object, OleObject):
                ole_object = self.embedded_object
                self.__ole_package_cache = OlePackage(ole_object)
                ole_10_native_stream = Ole10NativeStream.read(ole_object.data)
                if ole_10_native_stream is not None:
                    encoding = Encoding.get_encoding(OlePackage.DefaultCodePage)
                    with MemoryStream(ole_10_native_stream.native_data) as memory_stream:
                        with BinaryReader(memory_stream, encoding) as reader:
                            self.__ole_package_cache.read(reader)
        return self.__ole_package_cache

    @property
    def ole_txid(self) -> int:
        return int(self.fetch_attr(shapeattr.OleTxid))

    @ole_txid.setter
    def ole_txid(self, value: int) -> None:
        self.set_attr(shapeattr.OleTxid, value)

    @property
    def ooxml_object(self) -> OoxmlObject:
        embedded_object = self.embedded_object
        return embedded_object if isinstance(embedded_object, OoxmlObject) else None

    @property
    def prog_id(self) -> str:
        embedded_object = self.embedded_object
        if embedded_object is not None and embedded_object.is_forms_2_ole_control_internal:
            return Forms2OleControl.get_prog_id(embedded_object.clsid_internal)

        return self.fetch_attr(shapeattr.OleProgID)

    @prog_id.setter
    def prog_id(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(shapeattr.OleProgID, value)

    @overload
    def save(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def save(self, fileName: str, /) -> None: ...
    def save(self, stream: typing.IO[bytes] | str, /) -> None:
        if isinstance(stream, str):
            with File.create(stream) as file_stream:
                self.save(file_stream)
            return

        if stream is None:
            raise ArgumentNullException("stream")

        if self.is_link:
            raise InvalidOperationException("This OLE object is linked, and cannot be saved. Only embedded OLE objects can be saved.")

        embedded_object = self.embedded_object
        if embedded_object is None:
            raise InvalidOperationException("There is no OLE or OOXML object for saving.")

        embedded_object.save_for_user(stream, self.__parent)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_shape_attr(key, value)

    def set_attr_if_not_default(self, key: int, value: object) -> None:
        if value is not None and not (value == ShapePr.fetch_default_attr(key)):
            self.__parent.set_shape_attr(key, value)
        else:
            self.__parent.remove_shape_attr(key)

    def set_ole_icon(self, isIcon: bool) -> None:
        self.set_attr_if_not_default(shapeattr.OleIcon, isIcon)

    @property
    def source_full_name(self) -> str:
        source_full_name = self.fetch_attr(shapeattr.OleSourceFullName)

        if not stringutil.has_chars(source_full_name) and self.ole_package is not None and self.ole_package.is_link:
            source_full_name = self.ole_package.file_name

        return source_full_name

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(shapeattr.OleSourceFullName, value)

    @property
    def source_item(self) -> str:
        return self.fetch_attr(shapeattr.OleSourceItem)

    @source_item.setter
    def source_item(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(shapeattr.OleSourceItem, value)

    @property
    def suggested_extension(self) -> str:
        embedded_object = self.embedded_object
        if embedded_object is not None:
            return embedded_object.get_extension_for_user(self.prog_id)
        return ""

    @property
    def suggested_file_name(self) -> str:
        embedded_object = self.embedded_object
        if embedded_object is not None:
            return embedded_object.get_file_name_for_user()
        return ""

    def update_draw_aspect_from_ole_object(self) -> None:
        if self.ole_object is not None:
            obj_info_stream = ObjInfoStream.read(self.ole_object.data)

            if obj_info_stream is not None:
                self.set_ole_icon(obj_info_stream.is_icon)

    get_raw_data = _api.as_bytes(get_raw_data)


from inspect import getattr_static as _static

OleFormat.get_ole_entry = _api.keywords(_static(OleFormat, 'get_ole_entry'), False, [['oleEntryName']])
OleFormat.save = _api.keywords(_static(OleFormat, 'save'), False, [['stream'], ['fileName']])
