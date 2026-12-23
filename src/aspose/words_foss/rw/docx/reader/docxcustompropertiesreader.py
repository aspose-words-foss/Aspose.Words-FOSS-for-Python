from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.properties.customdocumentproperties import CustomDocumentProperties
    from aspose.words_foss.rw.docx.reader.docxreader import DocxReader
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')


def read(reader: DocxReader) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_custom_properties(reader) is not _fast_paths.DECLINED:
            return
    _read_custom_properties_port(reader)

def _read_custom_properties_port(reader: DocxReader) -> None:
    xmlReader = reader.create_package_child_part_reader(reader.rel_types.custom_properties)
    # WORDSNET-27423 MS Word allows opening and reading custom properties if the document has a strict compliance,
    # but the custom.xml file has a schema url from a transitional compliance.
    # Lets try to create a reader with url from transitional compliance, if the reader is null.
    if xmlReader is None and reader.document.compliance_info.compliance == OoxmlComplianceCore.IsoStrict:
        xmlReader = reader.create_package_child_part_reader(
            DocxRelationshipTypes.get_type(DocxRelationshipType.CustomProperties, False))
    # If the reader still null, ignore the properties.
    if xmlReader is None:
        return

    props = reader.document.custom_document_properties

    while xmlReader.read_child("Properties"):
        if xmlReader.local_name == "property":
            read_property(props, xmlReader)
        else:
            xmlReader.ignore_element()


def read_property(props: CustomDocumentProperties, xmlReader: DocxXmlReader) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_custom_property(props, xmlReader) is not _fast_paths.DECLINED:
            return
    _read_custom_property_port(props, xmlReader)

def _read_custom_property_port(props: CustomDocumentProperties, xmlReader: DocxXmlReader) -> None:
    # Example:
    #   <property fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}" pid="4" name="_AuthorEmail">
    #       <vt:lpwstr>kpaul@boomerang.com</vt:lpwstr>
    #   </property>

    name = None
    linkTarget = None

    while xmlReader.move_to_next_attribute():
        attr = xmlReader.local_name
        if attr == "fmtid":
            # Can be ignored.
            pass
        elif attr == "pid":
            # RK It actually looks it is better to ignore property id and generate new one.
            # This allows for "more" resiliency in case pid is not specified in DOCX.
            pass
        elif attr == "name":
            name = xmlReader.value
        elif attr == "linkTarget":
            linkTarget = xmlReader.value
        else:
            # Do nothing.
            pass

    # Property should have name.
    if not stringutil.has_chars(name):
        return

    while xmlReader.read_child("property"):
        prop = None
        kind = xmlReader.local_name

        if kind == "bool":  # vt:bool
            props.add_safe(name, xmlReader.read_bool_string(False))
        elif kind == "i4":  # vt:i4
            prop = props.add_safe(name, xmlReader.read_string_as_int())
        elif kind == "r8":  # vt:r8
            prop = props.add_safe(name, formatterpal.parse_double(xmlReader.read_string()))
        elif kind == "lpwstr":  # vt:lpwstr
            # WORDSNET-9275/9830/11735 x000D and x000B is the hexadecimal equivalent of 13, which is the ascii value of
            # a carriage return, MS Word does not show this.
            prop = props.add_safe(name, xmlReader.read_string_convert_special_characters(True))
        elif kind == "filetime":  # vt:filetime
            props.add_safe(name, formatterpal.xml_to_date_time(xmlReader.read_string()))
        else:
            xmlReader.ignore_element()

        if stringutil.has_chars(linkTarget) and prop is not None:
            prop.link_target = linkTarget
