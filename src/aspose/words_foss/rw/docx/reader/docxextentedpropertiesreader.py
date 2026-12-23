from __future__ import annotations
from aspose.words_foss.model.nrx.nrxxmlutil import xml_to_version_number
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml import anyxmltexthandlingconsts
    from aspose.words_foss.model.properties.documentsecurity import DocumentSecurity
    from aspose.words_foss.rw.docx.reader.docxreader import DocxReader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.properties import propertyname
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    anyxmltexthandlingconsts = _lazy_import(globals(), 'anyxmltexthandlingconsts', 'aspose.foundation.xml', 'anyxmltexthandlingconsts')
    DocumentSecurity = _lazy_import(globals(), 'DocumentSecurity', 'aspose.words_foss.model.properties.documentsecurity', 'DocumentSecurity')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')


def read(reader: DocxReader) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_extended_properties(reader) is not _fast_paths.DECLINED:
            return
    _read_extended_properties_port(reader)

def _read_extended_properties_port(reader: DocxReader) -> None:
    xmlReader = reader.create_package_child_part_reader(reader.rel_types.extended_properties)
    if xmlReader is None:
        return

    props = reader.document.built_in_document_properties

    while xmlReader.read_child("Properties"):
        name = xmlReader.local_name
        if name == "Template":
            props.template = xmlReader.read_string()
        elif name == "TotalTime":
            props.set_total_editing_time_safe(xmlReader.read_string_as_int())
        elif name == "Pages":
            props.pages = xmlReader.read_string_as_int()
        elif name == "Words":
            props.words = xmlReader.read_string_as_int()
        elif name == "Characters":
            props.characters = xmlReader.read_string_as_int()
        elif name == "Application":
            props.name_of_application = xmlReader.read_string()
        elif name == "DocSecurity":
            props.security = DocumentSecurity(xmlReader.read_string_as_int())
        elif name == "Lines":
            props.lines = xmlReader.read_string_as_int()
        elif name == "Paragraphs":
            props.paragraphs = xmlReader.read_string_as_int()
        elif name == "HeadingPairs":
            props.heading_pairs = read_heading_pairs(xmlReader)
        elif name == "TitlesOfParts":
            props.titles_of_parts = read_titles_of_parts(xmlReader)
        elif name == "Manager":
            props.manager = xmlReader.read_string()
        elif name == "Company":
            props.company = xmlReader.read_string()
        elif name == "LinksUpToDate":
            # Not in model. Ignored.
            pass
        elif name == "CharactersWithSpaces":
            props.characters_with_spaces = xmlReader.read_string_as_int()
        elif name == "HLinks":
            # Not in model. Ignored.
            pass
        elif name == "HyperlinkBase":
            props.hyperlink_base = xmlReader.read_string()
        elif name == "AppVersion":
            props.version = xml_to_version_number(xmlReader.read_string())
        elif name == "DigSig":
            # Ignore because this is only used in the binary Excel documents.
            pass
        elif name in (propertyname.ScaleCrop, propertyname.SharedDoc, propertyname.HyperlinksChanged):
            # WORDSNET-27690 Extended document properties are written as int rather than as bool.
            val = xmlReader.read_string()
            if formatterpal.is_bool_true_false(val):
                props.set_property(xmlReader.local_name, formatterpal.parse_bool_true_false(val))
        else:
            xmlReader.ignore_element()


def read_heading_pairs(xmlReader: DocxXmlReader) -> list[object]:
    while xmlReader.read_child("HeadingPairs"):
        if xmlReader.local_name == "vector":
            return read_vector(xmlReader)
    return []


def read_titles_of_parts(xmlReader: DocxXmlReader) -> list[str]:
    while xmlReader.read_child("TitlesOfParts"):
        if xmlReader.local_name == "vector":
            # Convert from an object array to a string array.
            objects = read_vector(xmlReader)
            result = list(objects)
            for item in result:
                if item is not None and not isinstance(item, str):
                    raise TypeError("Object must be of type String.")
            return result
    return []


def read_variant(xmlReader: DocxXmlReader) -> object:
    while xmlReader.read_child("variant"):
        name = xmlReader.local_name
        if name == "lpstr":
            return xmlReader.read_string()
        if name == "i4":
            return xmlReader.read_string_as_int()
    return None


def read_vector(xmlReader: DocxXmlReader) -> list[object]:
    length = 0
    while xmlReader.move_to_next_attribute():
        name = xmlReader.local_name
        if name == "size":
            length = xmlReader.value_as_int
        # "baseType" and any other attribute: nothing to do, any is read as array objects.

    result = [None] * length
    index = 0
    while xmlReader.read_child_with_text_values("vector", anyxmltexthandlingconsts.TextAndSignificant):
        name = xmlReader.local_name
        if name == "variant":
            value = read_variant(xmlReader)
        elif name == "lpstr":
            value = xmlReader.read_string()
        else:
            continue
        if not 0 <= index < len(result):
            raise IndexError("Index was outside the bounds of the array.")
        result[index] = value
        index += 1

    return result