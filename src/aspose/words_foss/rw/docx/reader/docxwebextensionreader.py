from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreader import DocxDocumentReader
    from aspose.words_foss.model.nrx.docxenum import docx_to_web_extension_binding_type
    from aspose.words_foss.model.nrx.docxenum import docx_to_web_extension_store_type
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.webextensions.webextension import WebExtension
    from aspose.words_foss.model.webextensions.webextensionbinding import WebExtensionBinding
    from aspose.words_foss.model.webextensions.collections.webextensionbindingcollection import WebExtensionBindingCollection
    from aspose.words_foss.model.webextensions.webextensionproperty import WebExtensionProperty
    from aspose.words_foss.model.webextensions.collections.webextensionpropertycollection import WebExtensionPropertyCollection
    from aspose.words_foss.model.webextensions.webextensionreference import WebExtensionReference
    from aspose.words_foss.model.webextensions.collections.webextensionreferencecollection import WebExtensionReferenceCollection
else:
    docx_to_web_extension_binding_type = _lazy_import(globals(), 'docx_to_web_extension_binding_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_web_extension_binding_type')
    docx_to_web_extension_store_type = _lazy_import(globals(), 'docx_to_web_extension_store_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_web_extension_store_type')
    WebExtensionBinding = _lazy_import(globals(), 'WebExtensionBinding', 'aspose.words_foss.model.webextensions.webextensionbinding', 'WebExtensionBinding')
    WebExtensionProperty = _lazy_import(globals(), 'WebExtensionProperty', 'aspose.words_foss.model.webextensions.webextensionproperty', 'WebExtensionProperty')
    WebExtensionReference = _lazy_import(globals(), 'WebExtensionReference', 'aspose.words_foss.model.webextensions.webextensionreference', 'WebExtensionReference')


def read_alternate_references(xmlReader: DocxXmlReader, references: WebExtensionReferenceCollection) -> None:
    while xmlReader.read_child("alternateReferences"):  # we:webextension
        local_name = xmlReader.local_name
        if local_name == "reference":
            reference = WebExtensionReference()
            references.add(reference)

            read_web_extension_reference(xmlReader, reference)
        else:
            xmlReader.ignore_element()


def read_web_extension(relId: str, reader: DocxDocumentReader, extension: WebExtension) -> None:

    web_extension_reader = reader.switch_to_part_reader_by_rel_id(relId)

    while web_extension_reader.move_to_next_attribute():
        local_name = web_extension_reader.local_name
        if local_name == "id":
            extension.id = web_extension_reader.value
        elif local_name == "frozen":
            extension.is_frozen = web_extension_reader.value_as_bool
        else:
            pass  # Do nothing.

    while web_extension_reader.read_child("webextension"):  # we:webextension
        local_name = web_extension_reader.local_name
        if local_name == "reference":
            read_web_extension_reference(web_extension_reader, extension.reference)
        elif local_name == "alternateReferences":
            read_alternate_references(web_extension_reader, extension.alternate_references)
        elif local_name == "properties":
            read_web_extension_property_bag(web_extension_reader, extension.properties)
        elif local_name == "bindings":
            read_web_extension_binding_list(web_extension_reader, extension.bindings)
        elif local_name == "snapshot":
            extension.snapshot = DmlFillReader.read_blip(reader)
        else:
            # For example "extLst", which may be ignored according to MS-OWEXML spec.
            web_extension_reader.ignore_element()

    reader.restore_part_reader()


def read_web_extension_binding(xmlReader: DocxXmlReader) -> WebExtensionBinding:
    binding = WebExtensionBinding()

    while xmlReader.move_to_next_attribute():  # we:binding
        local_name = xmlReader.local_name
        if local_name == "id":
            binding.id = xmlReader.value
        elif local_name == "appref":
            binding.app_ref = xmlReader.value
        elif local_name == "type":
            binding.binding_type = docx_to_web_extension_binding_type(xmlReader.value.lower())
        else:
            pass  # Do nothing.

    # "WebExtensionBinding" has one child node "extLst" which may be ignored according to MS-OWEXML spec.

    return binding


def read_web_extension_binding_list(xmlReader: DocxXmlReader, bindings: WebExtensionBindingCollection) -> None:
    while xmlReader.read_child("bindings"):  # we:bindings
        local_name = xmlReader.local_name
        if local_name == "binding":
            binding = read_web_extension_binding(xmlReader)
            bindings.add(binding)
        else:
            xmlReader.ignore_element()


def read_web_extension_property(xmlReader: DocxXmlReader) -> WebExtensionProperty:
    prop = WebExtensionProperty()

    while xmlReader.move_to_next_attribute():  # we:property
        local_name = xmlReader.local_name
        if local_name == "name":
            prop.name = xmlReader.value
        elif local_name == "value":
            prop.value = xmlReader.value
        else:
            pass  # Do nothing.

    return prop


def read_web_extension_property_bag(xmlReader: DocxXmlReader, properties: WebExtensionPropertyCollection) -> None:
    while xmlReader.read_child("properties"):  # we:properties
        local_name = xmlReader.local_name
        if local_name == "property":
            prop = read_web_extension_property(xmlReader)
            properties.add(prop)
        else:
            xmlReader.ignore_element()


def read_web_extension_reference(xmlReader: DocxXmlReader, reference: WebExtensionReference) -> None:
    while xmlReader.move_to_next_attribute():
        local_name = xmlReader.local_name
        if local_name == "id":
            reference.id = xmlReader.value
        elif local_name == "store":
            reference.store = xmlReader.value
        elif local_name == "version":
            reference.version = xmlReader.value
        elif local_name == "storeType":
            reference.store_type = docx_to_web_extension_store_type(xmlReader.value.lower())
        else:
            pass  # Do nothing.

    # "WebExtensionReference" has one child node "extLst" which may be ignored according to MS-OWEXML spec.