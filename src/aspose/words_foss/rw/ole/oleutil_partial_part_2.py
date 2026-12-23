from __future__ import annotations
import datetime
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import File
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.ole2.linkinfostream import LinkInfoStream
    from aspose.words_foss.rw.ole.oleembeddingtype import OleEmbeddingType
    from aspose.words_foss.rw.ole.ole2.olestream import OleStream
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import add_default_streams
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import add_obj_info_stream
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    LinkInfoStream = _lazy_import(globals(), 'LinkInfoStream', 'aspose.words_foss.rw.ole.ole2.linkinfostream', 'LinkInfoStream')
    OleEmbeddingType = _lazy_import(globals(), 'OleEmbeddingType', 'aspose.words_foss.rw.ole.oleembeddingtype', 'OleEmbeddingType')
    OleStream = _lazy_import(globals(), 'OleStream', 'aspose.words_foss.rw.ole.ole2.olestream', 'OleStream')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    add_default_streams = _lazy_import(globals(), 'add_default_streams', 'aspose.words_foss.rw.ole.oleutil_partial_part_1', 'add_default_streams')
    add_obj_info_stream = _lazy_import(globals(), 'add_obj_info_stream', 'aspose.words_foss.rw.ole.oleutil_partial_part_1', 'add_obj_info_stream')


def as_ole_2_storage(stream: typing.IO[bytes]) -> MemoryStorage:
    fs = FileSystem(stream)
    ole_data = fs.root

    return ole_data


def create_as_link(fileName: str, asIcon: bool, oleInfo: "OleRegistryInfo") -> "OleObject":
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject

    ole_data = MemoryStorage(oleutil.ClsidStdLink)

    add_obj_info_stream(ole_data, asIcon, True)

    link_info_stream = LinkInfoStream("", fileName)
    link_info_stream.write(ole_data)

    ole_stream = OleStream(OleObjectType.Linked)
    ole_stream.path = fileName
    ole_stream.cls_id = oleInfo.ClsId

    if oleutil.__test_mode:
        ole_stream.local_check_update_time = oleutil.__test_date_time
        ole_stream.local_update_time = oleutil.__test_date_time
        ole_stream.remote_update_time = oleutil.__test_date_time
    else:
        ole_stream.local_check_update_time = datetime.datetime.now()
        ole_stream.local_update_time = datetime.datetime.now()
        ole_stream.remote_update_time = datetime.datetime.now()

    ole_stream.write(ole_data)

    return OleObject(ole_data)


@overload
def create_embedded_ole_object(fileName: str, asIcon: bool, oleInfo: "OleRegistryInfo", /) -> "OleObject": ...
@overload
def create_embedded_ole_object(stream: typing.IO[bytes], progId: str, fileName: str, asIcon: bool, /) -> "OleObject": ...
def create_embedded_ole_object(fileName: str | typing.IO[bytes], asIcon: bool | str, oleInfo: "OleRegistryInfo | str", asIcon_4: bool = ..., /) -> "OleObject":
    if asIcon_4 is ...:
        from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo

        file_name = fileName
        as_icon = asIcon
        ole_info = oleInfo
        if ole_info is None:
            dot = file_name.rfind(".")
            slash = file_name.rfind("/")
            if dot > slash and dot != len(file_name) - 1:
                file_ext = file_name[dot:]
            else:
                file_ext = ""
            ole_info = OleRegistryInfo.get_by_file_ext(file_ext)

        with File.open_read(file_name) as file_stream:
            return create_embedded_ole_object(file_stream, ole_info.ProgId, file_name, as_icon)

    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo

    stream = fileName
    prog_id = asIcon
    file_name = oleInfo
    as_icon = asIcon_4
    ole_info = OleRegistryInfo.get_by_prog_id(prog_id)
    embedding_type = ole_info.EmbeddingType
    if embedding_type == OleEmbeddingType.Ole1NativeStream:
        ole_data = oleutil.as_ole_1_native(stream, ole_info.ClsId)
    elif embedding_type == OleEmbeddingType.Ole2StreamContents:
        ole_data = oleutil.as_named_stream(stream, "CONTENTS", ole_info.ClsId)
    elif embedding_type == OleEmbeddingType.Ole2StreamPackage:
        ole_data = oleutil.as_named_stream(stream, "Package", ole_info.ClsId)
    elif embedding_type == OleEmbeddingType.Ole2StreamEmbeddedOdf:
        ole_data = oleutil.as_named_stream(stream, "EmbeddedOdf", ole_info.ClsId)
    elif embedding_type == OleEmbeddingType.Ole2StreamEquationNative:
        ole_data = oleutil.as_named_stream(stream, "Equation Native", ole_info.ClsId)
    elif embedding_type == OleEmbeddingType.Ole2Storage:
        ole_data = as_ole_2_storage(stream)
    elif embedding_type == OleEmbeddingType.Ole1Package:
        ole_data = oleutil.as_ole_1_package(stream, file_name)
    else:
        raise InvalidOperationException("Unexpected OleEmbeddingType.")

    add_default_streams(ole_data, ole_info.ClsId, prog_id, ole_info.UserType, as_icon)

    return OleObject(ole_data)


def create_linked_ole_object(fileName: str, asIcon: bool, oleInfo: "OleRegistryInfo") -> "OleObject":
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo

    if oleInfo is None:
        dot = fileName.rfind(".")
        slash = fileName.rfind("/")
        if dot > slash and dot != len(fileName) - 1:
            file_ext = fileName[dot:]
        else:
            file_ext = ""
        oleInfo = OleRegistryInfo.get_by_file_ext(file_ext)

    # WORDSNET-15431 If the OLE info is Package, embed a package that contains a link to the specified file.
    if oleInfo.ClsId.upper() == OleRegistryInfo.PackageClsId.upper():
        ole_data = oleutil.as_ole_1_package(None, fileName)
        add_default_streams(ole_data, oleInfo.ClsId, oleInfo.ProgId, oleInfo.UserType, asIcon)
        return OleObject(ole_data)
    else:
        return create_as_link(fileName, asIcon, oleInfo)


@overload
def create_ole_object(stream: typing.IO[bytes], progId: str, asIcon: bool, /) -> "OleObject": ...
@overload
def create_ole_object(fileName: str, isLinked: bool, asIcon: bool, oleInfo: "OleRegistryInfo", /) -> "OleObject": ...
def create_ole_object(stream: typing.IO[bytes] | str, progId: str | bool, asIcon: bool, oleInfo: "OleRegistryInfo" = ..., /) -> "OleObject":
    if oleInfo is ...:
        return create_embedded_ole_object(stream, progId, None, asIcon)

    file_name = stream
    is_linked = progId
    if is_linked:
        return create_linked_ole_object(file_name, asIcon, oleInfo)
    return create_embedded_ole_object(file_name, asIcon, oleInfo)


def get_content_type(progId: str) -> str:
    # RK Word 2007 seems to write specific content types for OLE objects created using Office applications.
    # Without writing a specific content type it will not be possible to edit the object in Word 2007.
    if progId.startswith("Excel.Sheet.8"):
        return docxcontenttype.Xls
    elif progId.startswith("Word.Document.8"):
        return docxcontenttype.Doc
    elif progId.startswith("PowerPoint.Show.8"):
        return docxcontenttype.Ppt
    elif progId.startswith("Visio.Drawing.11"):
        return docxcontenttype.Vsd
    else:
        return docxcontenttype.OleObject


def to_nullable_bool(value: str) -> NullableBool:
    if value == "0":
        return NullableBool.False_
    elif value == "1":
        return NullableBool.True_
    else:
        return NullableBool.NotDefined


@overload
def to_string(value: NullableBool, /) -> str: ...
@overload
def to_string(type: Forms2OleControlType, /) -> str: ...
def to_string(value: NullableBool | Forms2OleControlType, /) -> str:
    if isinstance(value, Forms2OleControlType):
        if value == Forms2OleControlType.OptionButton:
            return "OptionButton"
        if value == Forms2OleControlType.Label:
            return "Label"
        if value == Forms2OleControlType.Textbox:
            return "TextBox"
        if value == Forms2OleControlType.CheckBox:
            return "CheckBox"
        if value == Forms2OleControlType.ToggleButton:
            return "ToggleButton"
        if value == Forms2OleControlType.SpinButton:
            return "SpinButton"
        if value == Forms2OleControlType.ComboBox:
            return "ComboBox"
        if value == Forms2OleControlType.Frame:
            return "Frame"
        if value == Forms2OleControlType.MultiPage:
            return "MultiPage"
        if value == Forms2OleControlType.CommandButton:
            return "CommandButton"
        if value == Forms2OleControlType.Image:
            return "Image"
        if value == Forms2OleControlType.ScrollBar:
            return "ScrollBar"
        if value == Forms2OleControlType.TabStrip:
            return "TabStrip"
        if value == Forms2OleControlType.ListBox:
            return "ListBox"
        if value == Forms2OleControlType.Form:
            return "Form"
        raise InvalidOperationException(f"Unexpected Forms2 OLE control type: {value.name}")
    if value == NullableBool.False_:
        return "0"
    if value == NullableBool.True_:
        return "1"
    return ""