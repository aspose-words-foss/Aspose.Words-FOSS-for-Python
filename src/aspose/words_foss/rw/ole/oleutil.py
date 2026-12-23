from __future__ import annotations
from aspose.words_foss.rw.ole.oleutil_partial_part_1 import get_ms_word_id, unhide_ooxml_excel_workbook, wrap_ooxml_package
from aspose.words_foss.rw.ole.oleutil_partial_part_2 import get_content_type, to_nullable_bool, to_string
import datetime
import os
import threading
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import add_comp_obj_stream
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import add_default_streams
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import add_obj_info_stream
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import get_ico_file
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import get_icon_caption
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import ico_file_library
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import wrap_odt_package
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import wrap_ole_10_native_data
    from aspose.words_foss.rw.ole.oleutil_partial_part_1 import wrap_package
    from aspose.words_foss.rw.ole.oleutil_partial_part_2 import as_ole_2_storage
    from aspose.words_foss.rw.ole.oleutil_partial_part_2 import create_as_link
    from aspose.words_foss.rw.ole.oleutil_partial_part_2 import create_embedded_ole_object
    from aspose.words_foss.rw.ole.oleutil_partial_part_2 import create_linked_ole_object
    from aspose.words_foss.rw.ole.oleutil_partial_part_2 import create_ole_object
    from aspose.foundation.base import bitutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.words_foss.rw.ole.ole2.ole10nativestream import Ole10NativeStream
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole.ole2.olestream import OleStream
    from aspose.words_foss.resourceutil import fetch_resource_stream
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    Ole10NativeStream = _lazy_import(globals(), 'Ole10NativeStream', 'aspose.words_foss.rw.ole.ole2.ole10nativestream', 'Ole10NativeStream')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    OleStream = _lazy_import(globals(), 'OleStream', 'aspose.words_foss.rw.ole.ole2.olestream', 'OleStream')
    fetch_resource_stream = _lazy_import(globals(), 'fetch_resource_stream', 'aspose.words_foss.resourceutil', 'fetch_resource_stream')

__test_mode: bool = False
OleVersion: int = 0x0501
Normal: str = "normal"
Packager: str = "packager"
IcoFileNameAndCaptions: dict[str, str] = {
    'bmp': 'Bitmap Image', 'doc': 'MS Word 97-2003 Document',
    'docm': 'MS Word Macro- Enabled Document', 'docx': 'Microsoft Word Document',
    'dot': 'MS Word 97-2003 Template', 'dotm': 'MS Word Macro- Enabled Template',
    'dotx': 'Microsoft Word Template', 'html': 'HTML Document', 'mpp': 'MS Project Document',
    'odp': 'OpenDocument Presentation', 'ods': 'OpenDocument Spreadsheet',
    'odt': 'OpenDocument Text', 'packager': 'Packager', 'pdf': 'Adobe Acrobat Document',
    'pot': 'MS PowerPoint 97-2003 Template', 'potm': 'MS PowerPoint Mcr-Enbld Template',
    'potx': 'MS PowerPoint Template', 'pps': 'MS PowerPoint 97-2003 Show',
    'ppsm': 'MS PowerPoint Mcr-Enbld Show', 'ppsx': 'MS PowerPoint Show',
    'ppt': 'MS PowerPoint 97-2003 Presentation', 'pptm': 'MS PowerPoint Mcr-Enbld Presentation',
    'pptx': 'MS PowerPoint Presentation', 'sldx': 'Microsoft PowerPoint Slide',
    'vsd': 'Microsoft Visio Document', 'xls': 'MS Excel 97-2003 Worksheet',
    'xlsb': 'MS Excel Binary Worksheet', 'xlsm': 'MS Excel Macro- Enabled Worksheet',
    'xlsx': 'Microsoft Excel Worksheet', 'xlt': 'MS Excel 97-2003 Template',
    'xltm': 'MS Excel Macro- Enabled Template', 'xltx': 'Microsoft Excel Template',
}
ClsidStdLink: str = "00000300-0000-0000-c000-000000000046"
__test_date_time: datetime.datetime = datetime.datetime(2013, 5, 3, 12, 23, 0)
__image_library_cache: StringToObjDictionary[list[int]] = None
__image_library_sync_root: threading.RLock = threading.RLock()
__ico_file_library_cache: StringToObjDictionary[list[int]] = None
__ico_file_library_sync_root: threading.RLock = threading.RLock()


def add_ico_file(name: str, resource: str) -> None:
    __ico_file_library_cache.add(
        name, streamutil.copy_stream_to_byte_array(fetch_resource_stream(resource)))


def add_image(name: str, resource: str) -> None:
    __image_library_cache.add(
        name, streamutil.copy_stream_to_byte_array(fetch_resource_stream(resource)))


def as_named_stream(stream: typing.IO[bytes], streamName: str, clsId: str) -> MemoryStorage:
    ole_data = MemoryStorage(clsId)

    ole_stream = OleStream(OleObjectType.Embedded)
    ole_stream.write(ole_data)

    dst_stream = MemoryStream()
    stream.seek(0)
    streamutil.copy_stream(stream, dst_stream)
    ole_data.add(streamName, dst_stream)

    return ole_data


def as_ole_1_native(stream: typing.IO[bytes], clsId: str) -> MemoryStorage:
    ole_data = MemoryStorage(clsId)

    ole_stream = OleStream(OleObjectType.Embedded)
    ole_stream.write(ole_data)

    ole10_native_stream = Ole10NativeStream()
    length = ((streams.length(stream) + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31
    native_data = [0] * length
    streamutil.read(stream, native_data, 0, length)
    ole10_native_stream.native_data = native_data
    ole10_native_stream.write(ole_data)

    return ole_data


def as_ole_1_package(stream: typing.IO[bytes], fileName: str) -> MemoryStorage:
    from aspose.words_foss.model.drawing.ole.olepackage import OlePackage
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo

    cls_id = OleRegistryInfo.get_ole_package().ClsId

    ole_data = MemoryStorage(cls_id)

    # We can't use empty name here, Word is failed to open such embedding.
    fileName = fileName if stringutil.has_chars(fileName) else "Unknown"

    package = OlePackage()
    package.display_name = os.path.basename(fileName)
    package.file_name = fileName
    package.TempFileName = fileName
    if stream is not None:
        package.Data = streamutil.copy_stream_to_byte_array(stream)

    # Make OLE package object.
    packager_stream = MemoryStream()
    packager_writer = BinaryWriter(packager_stream)
    package.write(packager_writer)

    # And write it as Ole10NativeStream.
    ole10_native_stream = Ole10NativeStream()
    ole10_native_stream.native_data = packager_stream.to_array()
    ole10_native_stream.write(ole_data)

    return ole_data


def get_original_file_name_from_ole_1(reader: BinaryReader) -> str:
    from aspose.words_foss.model.drawing.ole.olepackage import OlePackage

    if reader is not None:
        package = OlePackage()

        # Skip dataLength.
        reader.read_int_32()
        package.read(reader)

        return package.display_name
    return ""


def image_library() -> StringToObjDictionary[list[int]]:
    global __image_library_cache

    if __image_library_cache is None:
        with __image_library_sync_root:
            if __image_library_cache is None:
                __image_library_cache = StringToObjDictionary()

                # If no image found.
                add_image(Packager, "Aspose.Words.Resources.OleIcons.packager.emf")

                # Image for Normal view.
                add_image(Normal, "Aspose.Words.Resources.OleIcons.normal.png")

                # Icons for HTML OLE radio button control.
                add_image("RadioChecked", "Aspose.Words.Resources.OleIcons.RadioChecked.wmf")
                add_image("RadioUnchecked", "Aspose.Words.Resources.OleIcons.RadioUnchecked.wmf")

    return __image_library_cache


@overload
def read_length_prefixed_ansi_string(reader: BinaryReader, /) -> str: ...
@overload
def read_length_prefixed_ansi_string(reader: BinaryReader, length: int, /) -> str: ...
def read_length_prefixed_ansi_string(reader: BinaryReader, length: int = ..., /) -> str:
    if length is Ellipsis:
        return read_length_prefixed_ansi_string(reader, reader.read_int_32())

    ret = ""

    if length > 0:
        data = reader.read_bytes(length - 1)
        reader.read_byte()
        ret = Encoding.get_encoding(1251).get_string(data)

    return ret


def set_test_mode() -> None:
    global __test_mode

    __test_mode = True


def unhide_excel_97_workbook(stream: typing.IO[bytes]) -> None:
    if stream is None:
        return

    stream.seek(0)
    reader = BinaryReader(stream)

    while stream.tell() < streams.length(stream):
        record_type = reader.read_int_16()
        size = reader.read_int_16()
        if record_type == 61:  # Looking for Window1 record
            reader.read_int_16()  # xWn
            reader.read_int_16()  # yWn
            reader.read_int_16()  # dxWn
            reader.read_int_16()  # dyWn
            flags = reader.read_byte()
            flags = bitutil.set_bit(flags, 0x0001, False)
            stream.seek(stream.tell() - 1)
            streams.write_byte(stream, flags & 0xFF)
            break
        else:
            stream.seek(stream.tell() + size)


def write_length_prefixed_ansi_string(writer: BinaryWriter, text: str) -> None:
    if stringutil.has_chars(text):
        write_length_prefixed_ansi_string_core(writer, text)
    else:
        writer.write_int_32(0x00)


def write_length_prefixed_ansi_string_core(writer: BinaryWriter, text: str) -> None:
    text = "" if text is None else text

    # C# Length counts UTF-16 code units; a character outside the BMP is two.
    units = len(text) + sum(1 for ch in text if ord(ch) > 0xFFFF)

    writer.write_int_32(units + 1)
    writer.write_bytes(Encoding.get_encoding(1251).get_bytes(text))
    writer.write_byte(0x00)