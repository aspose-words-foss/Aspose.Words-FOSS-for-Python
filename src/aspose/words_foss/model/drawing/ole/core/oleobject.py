from __future__ import annotations

import re
import typing
from typing import overload

from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.ole.ole2.attachdescstream import AttachDescStream
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.rw.ole.ole2.ocxnamestream import OcxNameStream
    from aspose.words_foss.model.drawing.ole.core.ole10header import Ole10Header
    from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.oleembeddingtype import OleEmbeddingType
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    AttachDescStream = _lazy_import(globals(), 'AttachDescStream', 'aspose.words_foss.rw.ole.ole2.attachdescstream', 'AttachDescStream')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    OcxNameStream = _lazy_import(globals(), 'OcxNameStream', 'aspose.words_foss.rw.ole.ole2.ocxnamestream', 'OcxNameStream')
    Ole10Header = _lazy_import(globals(), 'Ole10Header', 'aspose.words_foss.model.drawing.ole.core.ole10header', 'Ole10Header')
    Ole2StreamBase = _lazy_import(globals(), 'Ole2StreamBase', 'aspose.words_foss.rw.ole.ole2.ole2streambase', 'Ole2StreamBase')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleEmbeddingType = _lazy_import(globals(), 'OleEmbeddingType', 'aspose.words_foss.rw.ole.oleembeddingtype', 'OleEmbeddingType')
    OleRegistryInfo = _lazy_import(globals(), 'OleRegistryInfo', 'aspose.words_foss.rw.ole.oleregistryinfo', 'OleRegistryInfo')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')


class OleObject(IEmbeddedObject):
    __mol_end_regex: re.Pattern[str] = re.compile(r"^M  END$", re.IGNORECASE | re.MULTILINE)
    __mol_prog_id: str = "ISISServer"

    @overload
    def __init__(self, data: MemoryStorage, /) -> None: ...
    @overload
    def __init__(self, id: int, data: MemoryStorage, /) -> None: ...
    def __init__(self, data: MemoryStorage | int, data_2: MemoryStorage = ..., /) -> None:
        if data_2 is ...:
            storage = data
            identifier = UniqueIdManager.generate_integer()
        else:
            storage = data_2
            identifier = data
        self.__data: MemoryStorage = storage
        self.__id: int = identifier

    @property
    def clsid_internal(self) -> str:
        return str(self.__data.clsid)

    def correct_office_extension(self, fileExt: str) -> str:
        if OleObject.is_office_ext(fileExt) and self.data is not None:
            if self.data.contains_key("Workbook"):
                return ".xls"
            if self.data.contains_key("WordDocument"):
                return ".doc"
            if self.data.contains_key("PowerPoint Document"):
                return ".ppt"
            if self.data.contains_key("VisioDocument"):
                return ".vsd"

        return fileExt

    def create_ole_10_native_reader(self) -> BinaryReader:
        code_page = 1251


        # WORDSNET-10249 Write nothing into the output stream for a zero-length Ole10NativeStream.
        stream = self.ole_10_native_stream
        if stream.length == 0:
            return None

        # WORDSNET-10248 Set the stream position to 0 before reading it.
        stream.position = 0

        return BinaryReader(stream, Encoding.get_encoding(code_page))

    @property
    def data(self) -> MemoryStorage:
        return self.__data

    @data.setter
    def data(self, value: MemoryStorage) -> None:
        self.__data = value

    def get_extension_for_outlook_attachment(self, progId: str) -> str:
        if progId.startswith("MailMsgAtt") or progId.startswith("Outlook.MsgAttach"):
            return ".msg"  # maybe

        if progId.startswith("Outlook.FileAttach"):
            attach_desc_stream = AttachDescStream.read(self.data)
            if attach_desc_stream is not None and stringutil.has_chars(attach_desc_stream.extension):
                return attach_desc_stream.extension

        return ""

    def get_extension_for_user(self, progId: str) -> str:
        if progId:
            # Try to look for ProgId in Registry database.
            ole_info = OleRegistryInfo.get_by_prog_id(progId)
            extension = self.correct_office_extension(ole_info.FileExt)
            if stringutil.has_chars(extension):
                return extension

            # Now try to get the extension of the Outlook attachment.
            extension = self.get_extension_for_outlook_attachment(progId)
            if extension:
                return extension

        # Try to get the extension from OLE10 native data.
        original_file_name = self.get_original_file_name_from_ole_1()
        if original_file_name:
            name = original_file_name.rsplit("/", 1)[-1]
            dot = name.rfind(".")
            return (name[dot:] if dot >= 0 else "").lower()

        # Try to get the extension by clsID.
        return OleRegistryInfo.get_extension_by_cls_id(self.data.clsid)

    def get_file_name_for_user(self) -> str:
        attach_desc = AttachDescStream.read(self.__data)

        if attach_desc is not None:
            return attach_desc.file_name

        original_file_name = self.get_original_file_name_from_ole_1()
        if original_file_name is None:
            return None
        name = original_file_name.rsplit("/", 1)[-1]
        dot = name.rfind(".")
        return name if dot < 0 else name[:dot]

    def get_name(self) -> str:

        ocx_name_stream = OcxNameStream.read(self.__data)
        if ocx_name_stream is None:
            return None

        return ocx_name_stream.value

    def get_ole_object(self) -> OleObject:
        return self

    def get_original_file_name_from_ole_1(self) -> str:
        if not self.is_ole_1:
            return ""

        reader = self.create_ole_10_native_reader()
        return oleutil.get_original_file_name_from_ole_1(reader)

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def is_empty(self) -> bool:
        return False

    @staticmethod
    def is_excel_12(progId: str) -> bool:
        return (progId.startswith("Excel.Sheet.12")
                or progId.startswith("Excel.SheetBinaryMacroEnabled.12")
                or progId.startswith("Excel.SheetMacroEnabled.12")
                or progId.startswith("Excel.Template")
                or progId.startswith("Excel.Template.MacroEnabled"))

    @property
    def is_forms_2_ole_control_internal(self) -> bool:
        return OleControl.is_forms_2_ole_clsid(self.clsid_internal)

    @staticmethod
    def is_office_ext(fileExt: str) -> bool:
        return fileExt in (".xlsx", ".docx", ".pptx", ".vsdx")

    @property
    def is_ole_1(self) -> bool:
        return self.ole_10_native_stream is not None

    @property
    def meta_stream(self) -> MemoryStream:
        return self.__data.get_stream_safe(Ole2StreamBase.MetaStreamName)

    @property
    def ole_10_native_stream(self) -> MemoryStream:
        return self.__data.get_stream_safe(Ole2StreamBase.Ole10NativeStreamName)

    @property
    def pic_stream(self) -> MemoryStream:
        return self.__data.get_stream_safe(Ole2StreamBase.PicStreamName)

    def save_for_user(self, stream: typing.IO[bytes], attrSource: IShapeAttrSource) -> None:
        prog_id = attrSource.fetch_shape_attr(shapeattr.OleProgID)

        if self.is_ole_1:
            self.save_ole_1_unwrap(stream, prog_id)
        else:
            self.save_ole_2_unwrap(stream, prog_id)

    def save_ole_1_unwrap(self, dstStream: typing.IO[bytes], progId: str) -> None:
        if stringutil.starts_with_ordinal_ignore_case(progId, self.__mol_prog_id) and self.unwrap_mol(dstStream):
            return

        reader = self.create_ole_10_native_reader()
        if reader is None:
            return

        header = Ole10Header(reader)
        # WORDSNET-3576: other OLE10 formats are not unpacked here.
        if header.Header1 == 0x0002:
            if header.Header2 == 0x0001:
                # WORDSNET-10087 Ole10NativeStream ends with filename2, so there is no content.
                pass
            elif header.Header2 == 0x0003:
                # Read content.
                content: list[int] = [0] * header.ContentLength
                reader.read(content, 0, len(content))
                streams.write(dstStream, content, 0, len(content))
            else:
                # Unknown value, stop reading and write nothing into the output stream.
                pass
        else:
            # We don't know how to parse this OLE data, simply save it as is, but without the length header.
            stream = self.ole_10_native_stream
            stream.position = 4
            streamutil.copy_stream(stream, dstStream)

    @staticmethod
    def save_ole_2_no_unwrap(stream: typing.IO[bytes], contentsStorage: MemoryStorage) -> None:
        fs = FileSystem(contentsStorage)
        fs.save(stream)

    def save_ole_2_unwrap(self, stream: typing.IO[bytes], progId: str) -> None:

        # If data doesn't exist, then there is nothing to save.
        if self.__data is None:
            return

        ole_info = OleRegistryInfo.get_by_prog_id(progId)
        # ProgId data may be empty or invalid. In this case, we determine OleRegistryInfo by CLSID.
        if stringutil.equals_ordinal_ignore_case(ole_info.ClsId, OleRegistryInfo.PackageClsId):
            ole_info = OleRegistryInfo.get_by_cls_id(self.__data.clsid)

        contents_stream = None
        contents_storage = None
        if ole_info.ProgId.startswith("Excel.Sheet.8"):
            workbook_stream = self.__data.get_stream_safe("Workbook")

            # WORDSNET-9995 The XLS file appears hidden in Excel after extracting. Unhide it before saving.
            oleutil.unhide_excel_97_workbook(workbook_stream)
        elif OleObject.is_excel_12(ole_info.ProgId):
            # WORDSNET-8477 Keep contents_stream as None if self.__data does not have the proper stream.
            if self.__data.contains_key("Package"):
                if ole_info.ProgId == "Excel.SheetBinaryMacroEnabled.12":
                    # Do not "unhide" Excel Binary Workbook because output is corrupted.
                    contents_stream = self.__data.get_stream_safe("Package")
                else:
                    package = self.__data.get_stream_safe("Package")
                    package.position = 0

                    # WORDSNET-26316 Detect OLE object embedded in nested package.
                    if FileSystem.is_structured_storage(package):
                        package = FileSystem(package).root.get_stream_safe("package")

                    contents_stream = MemoryStream()

                    # WORDSNET-6032 The XLSX file appears hidden in Excel after extracting. Unhide it before saving.
                    oleutil.unhide_ooxml_excel_workbook(package, contents_stream)
            elif self.__data.contains_key("Workbook"):
                # WORDSNET-8477 Unwrap Excel97Workbook based on self.__data content.
                oleutil.unhide_excel_97_workbook(self.__data.get_stream_safe("Workbook"))
        elif ole_info.EmbeddingType == OleEmbeddingType.Ole2StreamPackage:
            # WORDSNET-12589 The XLSX file is wrapped into a structured storage. Extract it.
            contents_stream = self.__data.get_stream_safe("Package")
        elif ole_info.EmbeddingType == OleEmbeddingType.Ole2StreamEmbeddedOdf:
            contents_stream = self.__data.get_stream_safe("EmbeddedOdf")
        elif progId.startswith("Outlook.FileAttach"):
            # WORDSNET-3983 Unwrap the Outlook attachment to extract the inner object.
            contents_stream = self.__data.get_stream_safe("AttachContents")
        elif ole_info.ProgId.startswith("AcroExch.Document") or ole_info.ProgId.startswith("Acrobat.Document"):
            # WORDSNET-5238 Extracted PDF document can't be opened by Adobe PDF Reader 7.
            contents_stream = self.__data.get_stream_safe("CONTENTS")
        elif progId.startswith("MailMsgAtt") or progId.startswith("Outlook.MsgAttach"):
            # WORDSNET-10314 and WORDSNET-4542 Unwrap MailMsgAtt and Outlook.MsgAttach objects.
            contents_storage = self.__data.get_storage_safe("MAPIMessage")
        elif progId.startswith("ISISServer"):
            # MOL - Chemical table file
            if self.unwrap_mol(stream):
                return
        elif ole_info.EmbeddingType == OleEmbeddingType.Ole1Package:
            # WORDSNET-27408 Extract OLE content from nested streams.
            if ole_info.ProgId == "PowerPoint.Slide.12":
                contents_stream = self.__data.get_stream_safe("Package")
            elif ole_info.ProgId == "WordPad.Document.1":
                contents_stream = self.__data.get_stream_safe("Contents")

        if contents_stream is not None:
            # We have an "unwrapped contents" stream, write it out.
            contents_stream.position = 0
            streamutil.copy_stream(contents_stream, stream)
        else:
            OleObject.save_ole_2_no_unwrap(stream, contents_storage if contents_storage is not None else self.__data)

    def unwrap_mol(self, stream: typing.IO[bytes]) -> bool:
        contents_stream = self.__data.get_stream_safe("CONTENTS")
        if contents_stream is None:
            return False

        buffer = contents_stream.get_buffer()
        encoding = Encoding.UTF8

        # Skip the first 4 bytes of contents.
        offset = 4
        contents = encoding.get_string(buffer, offset, int(contents_stream.length) - offset)

        match = self.__mol_end_regex.search(contents)
        if match is None:
            return False

        length = match.end()
        # Include \n
        if length < len(contents):
            length += 1
        if contents[length - 1] == "\r" and length < len(contents) and contents[length] == "\n":
            length += 1

        mol_contents = contents[:length]

        data = encoding.get_bytes(mol_contents)
        streams.write(stream, data, 0, len(data))

        return True