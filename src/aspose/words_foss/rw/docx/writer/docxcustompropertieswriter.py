from __future__ import annotations
from aspose.words_foss.model.nrx.docxcontenttype import CustomProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.nrxdocpropertieswriter import has_writable_properties
    from aspose.words_foss.rw.nrx.writer.nrxdocpropertieswriter import is_writable_property
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.properties.propertytype import PropertyType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DocumentProperty = _lazy_import(globals(), 'DocumentProperty', 'aspose.words_foss.model.properties.documentproperty', 'DocumentProperty')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    has_writable_properties = _lazy_import(globals(), 'has_writable_properties', 'aspose.words_foss.rw.nrx.writer.nrxdocpropertieswriter', 'has_writable_properties')
    is_writable_property = _lazy_import(globals(), 'is_writable_property', 'aspose.words_foss.rw.nrx.writer.nrxdocpropertieswriter', 'is_writable_property')
    PropertyType = _lazy_import(globals(), 'PropertyType', 'aspose.words_foss.model.properties.propertytype', 'PropertyType')


def write(writer: DocxWriter) -> None:
    doc = writer.document

    if not has_writable_properties(doc.custom_document_properties):
        return

    builder = writer.create_part_and_builder(
        "/docProps/custom.xml", CustomProperties, writer.rel_types.custom_properties
    )
    builder.start_custom_properties_document_part()

    # RK It looks like MS Word here generates property ids instead of using existing ones, we do the same.
    pid = DocumentProperty.MinUserPropId
    for prop in doc.custom_document_properties:
        if is_writable_property(prop):
            builder.start_element("property")
            # This is the standard guid for the custom document properties.
            builder.write_attribute_string("fmtid", "{D5CDD505-2E9C-101B-9397-08002B2CF9AE}")
            builder.write_attribute_string("pid", formatterpal.int_to_xml(pid))
            builder.write_attribute_string("name", prop.name)
            builder.write_attribute("linkTarget", prop.link_target)
            write_property_value(prop, builder)
            builder.end_element()
            pid += 1

    builder.end_document()  # Properties


def write_property_value(prop: DocumentProperty, builder: NrxXmlBuilder) -> None:
    if prop.type_ == PropertyType.Boolean:
        builder.start_element("vt:bool")
        builder.write_string("true" if prop.to_bool() else "false")
        builder.end_element()
    elif prop.type_ == PropertyType.Number:
        builder.start_element("vt:i4")
        builder.write_string(formatterpal.int_to_xml(prop.to_int()))
        builder.end_element()
    elif prop.type_ == PropertyType.Double:
        builder.start_element("vt:r8")
        builder.write_string(formatterpal.double_to_str(prop.to_double()))
        builder.end_element()
    elif prop.type_ == PropertyType.String:
        builder.start_element("vt:lpwstr")
        builder.write_string_convert_special_characters(prop.value)
        builder.end_element()
    elif prop.type_ == PropertyType.DateTime:
        builder.start_element("vt:filetime")
        builder.write_string(formatterpal.date_time_to_xml_utc(prop.to_date_time()))
        builder.end_element()
    else:
        # We should not get here because we are not writing properties without a value as
        # it makes an OOXML document that MS Word refuses to open.
        raise InvalidOperationException("Unexpected property type.")