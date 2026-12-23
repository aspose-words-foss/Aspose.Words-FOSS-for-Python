from __future__ import annotations
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml import anyxmltexthandlingconsts
    from aspose.words_foss.model.properties.builtindocumentproperties import BuiltInDocumentProperties
    from aspose.words_foss.rw.docx.reader.docxreader import DocxReader
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.properties import propertyname
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    anyxmltexthandlingconsts = _lazy_import(globals(), 'anyxmltexthandlingconsts', 'aspose.foundation.xml', 'anyxmltexthandlingconsts')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')


def parse_keywords(props: BuiltInDocumentProperties, xmlReader: DocxXmlReader) -> None:
    keywords = StringBuilder()
    # Read pre-ISO29500 style keywords represented as <keywords>key1, key2, key3</keywords>
    # as well as ISO29500 style keywords:
    # <keywords><value>key2</value><value>key3</value></keywords>
    while xmlReader.read_child_with_text_values("keywords", anyxmltexthandlingconsts.TextAndSignificant):
        local_name = xmlReader.local_name
        if local_name == "value":
            # process ISO29500 styled keywords e.g. <value>key1</value>
            xmlReader.compliance_info.mark_as_iso_transitional()
            keywords.append(xmlReader.read_string())
            keywords.append(", ")
        else:
            # assume we deal with pre-ISO29500 keywords which are plain text.
            props.keywords = xmlReader.value

    # although this case seems extra-care, combine new and old style keywords
    if keywords.length != 0:
        if len(props.keywords) > 0:
            props.keywords = keywords.to_string() + props.keywords
        else:
            props.keywords = keywords.to_string(0, keywords.length - 2)


def read(reader: DocxReader) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_core_properties(reader) is not _fast_paths.DECLINED:
            return
    _read_core_properties_port(reader)

def _read_core_properties_port(reader: DocxReader) -> None:
    xml_reader = reader.create_package_child_part_reader(reader.rel_types.core_properties)
    if xml_reader is None:
        return

    props = reader.document.built_in_document_properties

    while xml_reader.read_child("coreProperties"):  # cp:coreProperties
        local_name = xml_reader.local_name
        if local_name == "title":  # dc:title
            props.title = xml_reader.read_string_convert_special_characters(False)
        elif local_name == "subject":  # dc:subject
            # FOSS
            props.subject = xml_reader.read_string()
        elif local_name == "creator":  # dc:creator
            props.author = xml_reader.read_string()
        elif local_name == "keywords":  # cp:keywords
            parse_keywords(props, xml_reader)
        elif local_name == "description":  # dc:description
            props.comments = xml_reader.read_string_convert_special_characters(False)
        elif local_name == "lastModifiedBy":  # cp:lastModifiedBy
            props.last_saved_by = xml_reader.read_string()
        elif local_name == "revision":  # cp:revision
            props.revision_number = xml_reader.read_string_as_int()
        elif local_name == "lastPrinted":  # cp:lastPrinted
            props.last_printed = formatterpal.xml_to_date_time(xml_reader.read_string())
        elif local_name == "created":  # dcterms:created
            props.created_time = formatterpal.xml_to_date_time(xml_reader.read_string())
        elif local_name == "modified":  # dcterms:modified
            props.last_saved_time = formatterpal.xml_to_date_time(xml_reader.read_string())
        elif local_name == "category":  # cp:category
            props.category = xml_reader.read_string()
        elif local_name == "contentStatus":  # cp:contentStatus
            props.content_status = xml_reader.read_string()
        elif local_name == "contentType":  # cp:contentType
            props.content_type = xml_reader.read_string()
        elif local_name == "language":  # dc:language
            props[propertyname.Language].value = xml_reader.read_string()
        elif local_name == "version":  # cp:version
            props[propertyname.DocVersion].value = xml_reader.read_string()
        else:
            xml_reader.ignore_element()
