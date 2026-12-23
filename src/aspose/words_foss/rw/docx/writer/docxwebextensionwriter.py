from __future__ import annotations

from typing import TYPE_CHECKING, TypeVar

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
else:
    DmlBlip = _lazy_import(globals(), 'DmlBlip', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblip', 'DmlBlip')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')

if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.webextensions.collections.basewebextensioncollection import BaseWebExtensionCollection
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter
    from aspose.words_foss.model.webextensions.webextension import WebExtension
    from aspose.words_foss.model.webextensions.collections.webextensionbindingcollection import WebExtensionBindingCollection
    from aspose.words_foss.model.webextensions.collections.webextensionpropertycollection import WebExtensionPropertyCollection
    from aspose.words_foss.model.webextensions.webextensionreference import WebExtensionReference
    from aspose.words_foss.model.webextensions.collections.webextensionreferencecollection import WebExtensionReferenceCollection

T = TypeVar("T")


class DocxWebExtensionWriter:
    def __init__(self, writer: DocxDocumentWriter) -> None:
        self.__writer: DocxDocumentWriter = writer

    @staticmethod
    def check_empty_collection(items: BaseWebExtensionCollection[T], builder: DocxBuilder, elementName: str) -> bool:
        is_empty = items.count == 0

        if is_empty:
            builder.write_empty_element(elementName)

        return is_empty

    @staticmethod
    def write(writer: DocxDocumentWriter, taskPanesPart: OpcPackagePart, extension: WebExtension) -> str:

        extension_writer = DocxWebExtensionWriter(writer)
        return extension_writer.write_core(taskPanesPart, extension)

    @staticmethod
    def write_alternate_references(builder: DocxBuilder, references: WebExtensionReferenceCollection) -> None:
        web_extension_alternate_references_element = "we:alternateReferences"
        if DocxWebExtensionWriter.check_empty_collection(references, builder, web_extension_alternate_references_element):
            return

        builder.start_element(web_extension_alternate_references_element)

        for reference in references:
            DocxWebExtensionWriter.write_reference(builder, reference)

        builder.end_element(web_extension_alternate_references_element)

    @staticmethod
    def write_bindings(builder: DocxBuilder, bindings: WebExtensionBindingCollection) -> None:
        web_extension_bindings_element = "we:bindings"
        if DocxWebExtensionWriter.check_empty_collection(bindings, builder, web_extension_bindings_element):
            return

        builder.start_element(web_extension_bindings_element)

        for binding in bindings:
            builder.write_element_with_attributes(
                "we:binding",
                "id", binding.id,
                "type", docxenum.web_extension_binding_type_to_docx(binding.binding_type),
                "appref", binding.app_ref,
            )

        builder.end_element(web_extension_bindings_element)

    def write_core(self, taskPanesPart: OpcPackagePart, extension: WebExtension) -> str:
        part_number = self.__writer.get_next_embedded_part_number(self.__writer.rel_types.web_extension)
        part_name = f"webextension{part_number}.xml"

        builder, rel_id = self.__writer.create_child_part_and_builder(
            taskPanesPart,
            part_name,
            docxcontenttype.WebExtension,
            self.__writer.rel_types.web_extension,
        )
        self.__writer.push_builder(builder)

        self.write_web_extension_core(builder, extension)

        self.__writer.pop_builder()
        return rel_id

    @staticmethod
    def write_properties(builder: DocxBuilder, properties: WebExtensionPropertyCollection) -> None:
        web_extension_properties_element = "we:properties"
        if DocxWebExtensionWriter.check_empty_collection(properties, builder, web_extension_properties_element):
            return

        builder.start_element(web_extension_properties_element)

        for prop in properties:
            builder.write_element_with_attributes("we:property", "name", prop.name, "value", prop.value)

        builder.end_element(web_extension_properties_element)

    @staticmethod
    def write_reference(builder: DocxBuilder, reference: WebExtensionReference) -> None:
        web_extension_reference_element = "we:reference"
        builder.start_element(web_extension_reference_element)

        builder.write_attribute_string("id", reference.id)
        builder.write_attribute_string("version", reference.version)
        builder.write_attribute_string("store", reference.store)
        builder.write_attribute_string(
            "storeType",
            docxenum.web_extension_store_type_to_docx(reference.store_type),
        )

        builder.end_element(web_extension_reference_element)

    def write_web_extension_core(self, builder: DocxBuilder, extension: WebExtension) -> None:
        web_extension_element = "we:webextension"
        builder.start_document(web_extension_element)

        builder.write_attribute_string(
            "xmlns:we",
            "http://schemas.microsoft.com/office/webextensions/webextension/2010/11",
        )
        builder.write_attribute_string("id", extension.id)
        builder.write_attribute_if_true("frozen", extension.is_frozen)

        DocxWebExtensionWriter.write_reference(builder, extension.reference)
        DocxWebExtensionWriter.write_alternate_references(builder, extension.alternate_references)
        DocxWebExtensionWriter.write_properties(builder, extension.properties)
        DocxWebExtensionWriter.write_bindings(builder, extension.bindings)

        snapshot_name = "we:snapshot"
        shan_shot = DmlBlip() if extension.snapshot is None else extension.snapshot
        dmlfillwriter.write_blip(shan_shot, self.__writer, snapshot_name)

        builder.end_document()