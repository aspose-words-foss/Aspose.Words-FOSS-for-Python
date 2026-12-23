import datetime

from aspose.foundation.common import formatterpal
from aspose.foundation.base import stringutil
from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder


def write(builder: AnyXmlBuilder, title: str, subject: str, creator: str, keywords: str, description: str, lastModifiedBy: str, revision: str, lastPrinted: datetime.datetime, created: datetime.datetime, modified: datetime.datetime, category: str, contentStatus: str, language: str, docVersion: str) -> None:
    builder.start_document("cp:coreProperties")

    builder.write_attribute_string("xmlns:cp", "http://schemas.openxmlformats.org/package/2006/metadata/core-properties")
    builder.write_attribute_string("xmlns:dc", "http://purl.org/dc/elements/1.1/")
    builder.write_attribute_string("xmlns:dcterms", "http://purl.org/dc/terms/")
    builder.write_attribute_string("xmlns:dcmitype", "http://purl.org/dc/dcmitype/")
    builder.write_attribute_string("xmlns:xsi", "http://www.w3.org/2001/XMLSchema-instance")

    builder.write_optional_element("dc:title", title)
    builder.write_optional_element("dc:subject", subject)
    builder.write_optional_element("dc:creator", creator)
    builder.write_optional_element("cp:keywords", keywords)

    if stringutil.has_chars(description):
        builder.start_element("dc:description")
        builder.write_string_convert_special_characters(description)
        builder.end_element("dc:description")

    builder.write_optional_element("cp:lastModifiedBy", lastModifiedBy)
    builder.write_element("cp:revision", revision)
    builder.write_optional_element("cp:lastPrinted", lastPrinted)
    write_optional_date(builder, "created", created)
    write_optional_date(builder, "modified", modified)
    builder.write_optional_element("cp:category", category)
    builder.write_optional_element("cp:contentStatus", contentStatus)
    builder.write_optional_element("dc:language", language)
    builder.write_optional_element("cp:version", docVersion)

    builder.end_document()


def write_optional_date(builder: AnyXmlBuilder, name: str, value: datetime.datetime) -> None:
    if value.year > 1:
        builder.start_element("dcterms:" + name)
        builder.write_attribute_string("xsi:type", "dcterms:W3CDTF")
        builder.write_string(formatterpal.date_time_to_xml_utc(value))
        builder.end_element()