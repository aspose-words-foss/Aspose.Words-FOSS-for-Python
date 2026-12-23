from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from dotnet.encoding import streams
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.document.vbadocumentevents import VbaDocumentEvents
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    VbaDocumentEvents = _lazy_import(globals(), 'VbaDocumentEvents', 'aspose.words_foss.model.document.vbadocumentevents', 'VbaDocumentEvents')


def has_doc_events(doc: Document) -> bool:
    return doc.vba_document_events != 0


def has_macro_names(doc: Document) -> bool:
    if doc.vba_project is None:
        return False

    macro_names = doc.vba_project.macro_names
    return (macro_names is not None) and (len(macro_names) > 0)


def write(writer: DocxDocumentWriter) -> None:
    if not writer.document.has_macros:
        return

    vba_part = write_vba_project(writer)
    write_vba_signature(writer, vba_part)
    write_vba_data(writer, vba_part)


def write_doc_event(events: VbaDocumentEvents, mask: VbaDocumentEvents, elemName: str, builder: AnyXmlBuilder) -> None:
    if (events & mask) != 0:
        builder.write_empty_element(elemName)


def write_doc_events(doc: Document, builder: AnyXmlBuilder) -> None:
    if not has_doc_events(doc):
        return

    builder.start_element("wne:docEvents")
    events = doc.vba_document_events
    write_doc_event(events, VbaDocumentEvents.New, "wne:eventDocNew", builder)
    write_doc_event(events, VbaDocumentEvents.Open, "wne:eventDocOpen", builder)
    write_doc_event(events, VbaDocumentEvents.Close, "wne:eventDocClose", builder)
    write_doc_event(events, VbaDocumentEvents.Sync, "wne:eventDocSync", builder)
    write_doc_event(events, VbaDocumentEvents.XmlAfterInsert, "wne:eventDocXmlAfterInsert", builder)
    write_doc_event(events, VbaDocumentEvents.XmlBeforeDelete, "wne:eventDocXmlBeforeDelete", builder)
    write_doc_event(events, VbaDocumentEvents.ContentControlAfterInsert, "wne:eventDocContentControlAfterInsert", builder)
    write_doc_event(events, VbaDocumentEvents.ContentControlBeforeDelete, "wne:eventDocContentControlBeforeDelete", builder)
    write_doc_event(events, VbaDocumentEvents.ContentControlOnExit, "wne:eventDocContentControlOnExit", builder)
    write_doc_event(events, VbaDocumentEvents.ContentControlOnEnter, "wne:eventDocContentControlOnEnter", builder)
    write_doc_event(events, VbaDocumentEvents.StoreUpdate, "wne:eventDocStoreUpdate", builder)
    write_doc_event(events, VbaDocumentEvents.ContentControlContentUpdate, "wne:eventDocContentControlContentUpdate", builder)
    write_doc_event(events, VbaDocumentEvents.BuildingBlockAfterInsert, "wne:eventDocBuildingBlockAfterInsert", builder)
    builder.end_element()  # docEvents


def write_mcds(doc: Document, builder: NrxXmlBuilder) -> None:
    if not has_macro_names(doc):
        return

    macro_names = doc.vba_project.macro_names
    builder.start_element("wne:mcds")
    for macro_name in macro_names:
        builder.start_element("wne:mcd")
        builder.write_attribute("wne:macroName", macro_name.upper())  # Must always be uppercase of name.
        builder.write_attribute("wne:name", macro_name)
        builder.write_attribute("wne:bEncrypt", "00")  # Must always be this value.
        builder.write_attribute("wne:cmg", "56")  # Must always be this value.
        builder.end_element()  # mcd
    builder.end_element()  # mcds


def write_vba_data(writer: DocxDocumentWriter, vbaPart: OpcPackagePart) -> None:

    doc = writer.document
    if not has_doc_events(doc) and not has_macro_names(doc):
        return

    builder, dummy_rel_id = writer.create_child_part_and_builder(
        vbaPart, "vbaData.xml", docxcontenttype.VbaData, writer.rel_types.vba_data)

    builder.start_document_with_standard_namespaces("wne:vbaSuppData")
    write_doc_events(writer.document, builder)
    write_mcds(writer.document, builder)
    builder.end_document()


def write_vba_project(writer: DocxDocumentWriter) -> OpcPackagePart:
    # Add the vba project part.
    vba_part = writer.package.create_child_part(
        writer.document_part, "vbaProject.bin", docxcontenttype.Vba, writer.rel_types.vba)

    # Save the vba project to the part.
    vba_fs = FileSystem(writer.document.vba_project.storage)
    vba_fs.save(vba_part.stream)

    return vba_part


def write_vba_signature(writer: DocxDocumentWriter, vbaPart: OpcPackagePart) -> None:

    doc = writer.document

    if doc.vba_project is None:
        return

    vba_signature = doc.vba_project.signature
    if vba_signature is None:
        return

    # Add the vba signature part.
    vba_signature_part = writer.package.create_child_part(
        vbaPart, "vbaProjectSignature.bin", docxcontenttype.VbaProjectSignature, writer.rel_types.vba_project_signature)

    # Save the vba signature to the part, stripping away the DOC prefix.
    streams.write(
        vba_signature_part.stream,
        vba_signature,
        Document.VbaSignaturePrefixLength,
        len(vba_signature) - Document.VbaSignaturePrefixLength)