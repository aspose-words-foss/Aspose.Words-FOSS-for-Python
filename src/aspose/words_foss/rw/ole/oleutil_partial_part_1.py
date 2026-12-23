from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging.opcpackage import OpcPackage
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StreamWriter
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.rw.ole.ole2.objinfostream import ObjInfoStream
    from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    OpcPackage = _lazy_import(globals(), 'OpcPackage', 'aspose.foundation.opcpackaging.opcpackage', 'OpcPackage')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    StreamWriter = _lazy_import(globals(), 'StreamWriter', 'dotnet.encoding', 'StreamWriter')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    ObjInfoStream = _lazy_import(globals(), 'ObjInfoStream', 'aspose.words_foss.rw.ole.ole2.objinfostream', 'ObjInfoStream')
    Ole2StreamBase = _lazy_import(globals(), 'Ole2StreamBase', 'aspose.words_foss.rw.ole.ole2.ole2streambase', 'Ole2StreamBase')


def add_comp_obj_stream(oleData: MemoryStorage, clsId: str, progId: str, userType: str) -> None:
    from aspose.words_foss.rw.ole.ole2.compobjstream import CompObjStream
    comp_obj_stream = CompObjStream()
    comp_obj_stream.prog_id = progId
    comp_obj_stream.clsid = clsId
    comp_obj_stream.user_type = userType
    comp_obj_stream.write(oleData)


def add_default_streams(oleData: MemoryStorage, clsId: str, progId: str, userType: str, asIcon: bool) -> None:
    if oleData.clsid in ("", "00000000-0000-0000-0000-000000000000"):
        oleData.clsid = clsId

    add_obj_info_stream(oleData, asIcon, False)

    if not oleData.contains_key(Ole2StreamBase.CompObjStreamName):
        add_comp_obj_stream(oleData, clsId, progId, userType)


def add_obj_info_stream(oleData: MemoryStorage, isIcon: bool, isLink: bool) -> None:
    obj_info_stream = ObjInfoStream.default_object(isIcon, isLink)
    obj_info_stream.write(oleData)


def get_ico_file(icoFileName: str) -> list[int]:
    from aspose.words_foss.rw.ole import oleutil
    library = ico_file_library()
    if icoFileName is not None and library.contains_key(icoFileName):
        return library[icoFileName]
    return library[oleutil.Packager]


def get_icon_caption(icoFileName: str) -> str:
    from aspose.words_foss.rw.ole import oleutil
    captions = oleutil.IcoFileNameAndCaptions
    if icoFileName is not None and icoFileName in captions:
        return captions[icoFileName]
    return captions[oleutil.Packager]


def get_ms_word_id(embeddedObject: IEmbeddedObject) -> str:
    return "_" + str(embeddedObject.id)


def ico_file_library() -> StringToObjDictionary[list[int]]:
    from aspose.words_foss.rw.ole import oleutil
    if oleutil.__ico_file_library_cache is None:
        with oleutil.__ico_file_library_sync_root:
            if oleutil.__ico_file_library_cache is None:
                oleutil.__ico_file_library_cache = StringToObjDictionary()
                for ico_file in oleutil.IcoFileNameAndCaptions.keys():
                    oleutil.add_ico_file(
                        ico_file,
                        f"Aspose.Words.Resources.OleIcons.{ico_file}.ico",
                    )
    return oleutil.__ico_file_library_cache


def unhide_ooxml_excel_workbook(stream: typing.IO[bytes], dstStream: typing.IO[bytes]) -> None:
    if stream is None:
        return

    stream.seek(0)
    package = OpcPackage(stream)

    # First try to get workbookPart by transitional DocxRelationshipType then by strict.
    workbook_part = package.get_part_by_relationship_type(
        None, DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, False)
    )

    if workbook_part is None:
        # Try to get workbookPart by strict DocxRelationshipType.
        workbook_part = package.get_part_by_relationship_type(
            None, DocxRelationshipTypes.get_type(DocxRelationshipType.OfficeDocument, True)
        )

    reader = StreamReader(workbook_part.stream)
    prev_xml = reader.read_to_end()
    xml = prev_xml.replace('visibility="hidden"', "")

    # WORDSNET-17333 Skip package recreating, when content was not changed.
    if len(prev_xml) > len(xml):
        # It is better to create a new stream than dealing with truncating the old one.
        workbook_part.stream = MemoryStream()
        writer = StreamWriter(workbook_part.stream, reader.current_encoding)
        writer.write(xml)
        writer.flush()

        package.save(dstStream)
    else:
        stream.seek(0)
        streamutil.copy_stream(stream, dstStream)


def wrap_odt_package(progId: str, stream: typing.IO[bytes], isIcon: bool) -> MemoryStorage:
    stream.seek(0)

    return wrap_package(progId, stream, "EmbeddedOdf", isIcon)


def wrap_ole_10_native_data(progId: str, nativeData: list[int]) -> MemoryStorage:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo
    cls_id = OleRegistryInfo.get_cls_id(progId)

    ole_data = oleutil.as_ole_1_native(MemoryStream(nativeData), cls_id)
    return ole_data


def wrap_ooxml_package(progId: str, ooxml: OoxmlObject, isIcon: bool) -> MemoryStorage:
    return wrap_package(progId, ooxml.stream, "Package", isIcon)


def wrap_package(progId: str, stream: typing.IO[bytes], streamName: str, isIcon: bool) -> MemoryStorage:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo
    cls_id = OleRegistryInfo.get_cls_id(progId)

    ole_data = oleutil.as_named_stream(stream, streamName, cls_id)
    add_obj_info_stream(ole_data, isIcon, False)
    add_comp_obj_stream(ole_data, cls_id, progId, "")

    return ole_data