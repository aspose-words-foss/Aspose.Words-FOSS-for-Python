from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import streams
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.vbadocumentevents import VbaDocumentEvents
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    VbaDocumentEvents = _lazy_import(globals(), 'VbaDocumentEvents', 'aspose.words_foss.model.document.vbadocumentevents', 'VbaDocumentEvents')


def read(reader: DocxDocumentReader) -> None:
    vba_part = read_vba_project(reader)
    if vba_part is None:
        return

    if reader.document.vba_project is not None:
        reader.document.vba_project.signature = read_vba_signature(reader, vba_part)

    read_vba_supplemental_data(reader, vba_part)


def read_doc_events(xmlReader: AnyXmlReader, doc: Document) -> None:
    events = VbaDocumentEvents(0)

    while xmlReader.read_child("docEvents"):
        name = xmlReader.local_name
        if name == "eventDocNew":
            events |= VbaDocumentEvents.New
        elif name == "eventDocOpen":
            events |= VbaDocumentEvents.Open
        elif name == "eventDocClose":
            events |= VbaDocumentEvents.Close
        elif name == "eventDocSync":
            events |= VbaDocumentEvents.Sync
        elif name == "eventDocXmlAfterInsert":
            events |= VbaDocumentEvents.XmlAfterInsert
        elif name == "eventDocXmlBeforeDelete":
            events |= VbaDocumentEvents.XmlBeforeDelete
        elif name == "eventDocContentControlAfterInsert":
            events |= VbaDocumentEvents.ContentControlAfterInsert
        elif name == "eventDocContentControlBeforeDelete":
            events |= VbaDocumentEvents.ContentControlBeforeDelete
        elif name == "eventDocContentControlOnExit":
            events |= VbaDocumentEvents.ContentControlOnExit
        elif name == "eventDocContentControlOnEnter":
            events |= VbaDocumentEvents.ContentControlOnEnter
        elif name == "eventDocStoreUpdate":
            events |= VbaDocumentEvents.StoreUpdate
        elif name == "eventDocContentControlContentUpdate":
            events |= VbaDocumentEvents.ContentControlContentUpdate
        elif name == "eventDocBuildingBlockAfterInsert":
            events |= VbaDocumentEvents.BuildingBlockAfterInsert
        else:
            xmlReader.ignore_element()

    doc.vba_document_events = events


def read_mcd(xmlReader: AnyXmlReader, doc: Document) -> None:
    while xmlReader.move_to_next_attribute():
        name = xmlReader.local_name
        if name == "name":
            # An ST_String attribute that specifies the name of the macro.
            if doc.vba_project is not None:
                doc.vba_project.add_macro_name(xmlReader.value)
        # macroName, menuHelp, bEncrypt and cmg are ignored on read.


def read_mcds(xmlReader: AnyXmlReader, doc: Document) -> None:
    while xmlReader.read_child("mcds"):
        if xmlReader.local_name == "mcd":
            read_mcd(xmlReader, doc)
        else:
            xmlReader.ignore_element()


def read_vba_project(reader: DocxDocumentReader) -> OpcPackagePart:
    vba_part = reader.get_part_by_relationship_type(reader.document_part, reader.rel_types.vba)
    if vba_part is None:
        return None

    # Load the VBA project into the model.
    vba_fs = FileSystem(vba_part.stream)
    reader.document.read_vba_project(vba_fs.root, None)

    return vba_part


def read_vba_signature(reader: DocxDocumentReader, vbaPart: OpcPackagePart) -> list[int]:

    vba_signature_part = reader.get_part_by_relationship_type(vbaPart, reader.rel_types.vba_project_signature)
    if vba_signature_part is None:
        return None

    # Load the vba signature into the model and synthesize the 8 byte prefix.
    sig_prefix_length = Document.VbaSignaturePrefixLength
    sig_stream = vba_signature_part.stream
    sig_length = ((streams.length(sig_stream) + 2**31) & 0xFFFFFFFF) - 2**31
    sig_with_prefix = [0] * (sig_prefix_length + sig_length)
    arrayutil.write_u_int_32_to_byte_array(sig_length, sig_with_prefix, 0)
    arrayutil.write_u_int_32_to_byte_array(sig_prefix_length, sig_with_prefix, 4)
    streamutil.read(sig_stream, sig_with_prefix, sig_prefix_length, sig_length)
    return sig_with_prefix


def read_vba_supplemental_data(reader: DocxDocumentReader, vbaPart: OpcPackagePart) -> None:

    vba_data_part = reader.get_part_by_relationship_type(vbaPart, reader.rel_types.vba_data)
    if vba_data_part is None:
        return

    xml_reader = NrxXmlReader(vba_data_part.stream)
    while xml_reader.read_child("vbaSuppData"):
        name = xml_reader.local_name
        if name == "docEvents":
            read_doc_events(xml_reader, reader.document)
        elif name == "mcds":
            read_mcds(xml_reader, reader.document)
        else:
            xml_reader.ignore_element()