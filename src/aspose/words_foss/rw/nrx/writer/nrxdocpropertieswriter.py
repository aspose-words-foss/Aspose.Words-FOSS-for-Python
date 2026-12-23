from __future__ import annotations
import unicodedata

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.ianyxmlbuilder import IAnyXmlBuilder
    from aspose.words_foss.model.properties.builtindocumentproperties import BuiltInDocumentProperties
    from aspose.words_foss.model.properties.customdocumentproperties import CustomDocumentProperties
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.properties.propertytype import PropertyType
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.properties import propertyname
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    PropertyType = _lazy_import(globals(), 'PropertyType', 'aspose.words_foss.model.properties.propertytype', 'PropertyType')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')


def has_writable_properties(props: CustomDocumentProperties) -> bool:
    for prop in props:
        if is_writable_property(prop):
            return True
    return False


def is_valid_char(ch: str, isFirst: bool) -> bool:
    # WORDSNET-26913 According to the documentation, a property name
    # can start with a letter or underline.
    category = unicodedata.category(ch)
    if category in ("Lu", "Ll", "Lt", "Lm", "Lo") or ch == "_":
        return True
    # Next characters can also contain digits, dashes and periods
    # without converting to hex.
    if not isFirst and (category == "Nd" or ch == "-" or ch == "."):
        return True

    return False


def is_writable_property(prop: DocumentProperty) -> bool:
    if prop.name.startswith("_PID_"):
        return False

    return is_writable_type(prop.type_)


def is_writable_type(type: PropertyType) -> bool:
    if type in (
        PropertyType.Boolean,
        PropertyType.DateTime,
        PropertyType.Double,
        PropertyType.Number,
        PropertyType.String,
    ):
        return True
    return False


def make_property_name_wml(name: str) -> str:
    sb = StringBuilder("o:")

    # C# indexes UTF-16 code units; split the name into those.
    data = name.encode("utf-16-le", "surrogatepass")
    units = [chr(int.from_bytes(data[k:k + 2], "little")) for k in range(0, len(data), 2)]
    for i, ch in enumerate(units):
        if is_valid_char(ch, i == 0):
            sb.append(ch)
        else:
            sb.append("_x")
            sb.append(formatterpal.int_to_str_x_4(ord(ch)))
            sb.append('_')

    return sb.to_string()


def prepare_string_value(value: str, isInsideHtmlComment: bool) -> str:
    # This will safely handle sequences of more than two minuses.
    return value.replace("--", "- ") if isInsideHtmlComment else value


def write_built_in_properties_wml(props: BuiltInDocumentProperties, builder: IAnyXmlBuilder, isInsideHtmlComment: bool) -> None:
    builder.start_element("o:DocumentProperties")

    write_optional_string_element(builder, "o:Title", props.title, isInsideHtmlComment)
    write_optional_string_element(builder, "o:Subject", props.subject, isInsideHtmlComment)
    write_optional_string_element(builder, "o:Author", props.author, isInsideHtmlComment)
    write_optional_string_element(builder, "o:Keywords", props.keywords, isInsideHtmlComment)
    write_optional_string_element(builder, "o:Description", props.comments, isInsideHtmlComment)
    write_optional_string_element(builder, "o:LastAuthor", props.last_saved_by, isInsideHtmlComment)
    builder.write_element("o:Revision", props.revision_number)

    # o:AppName is not written: MS Word treats it as an error in WordML.

    builder.write_element("o:TotalTime", props.total_editing_time)
    builder.write_optional_element("o:LastPrinted", props.last_printed)
    builder.write_optional_element("o:Created", props.created_time)
    builder.write_optional_element("o:LastSaved", props.last_saved_time)
    builder.write_element("o:Pages", props.pages)
    builder.write_element("o:Words", props.words)
    builder.write_element("o:Characters", props.characters)
    write_optional_string_element(builder, "o:Category", props.category, isInsideHtmlComment)

    # o:PresentationFormat is not used in WordML.

    write_optional_string_element(builder, "o:Manager", props.manager, isInsideHtmlComment)
    write_optional_string_element(builder, "o:Company", props.company, isInsideHtmlComment)

    # o:Guid is skipped.

    write_optional_string_element(builder, "o:HyperlinkBase", props.hyperlink_base, isInsideHtmlComment)

    bytes_prop = props[propertyname.Bytes]
    if (bytes_prop.default_value_internal is None) and (bytes_prop.to_int() > 0):
        builder.write_element("o:Bytes", props.bytes)

    builder.write_element("o:Lines", props.lines)
    builder.write_element("o:Paragraphs", props.paragraphs)
    builder.write_element("o:CharactersWithSpaces", props.characters_with_spaces)

    builder.write_element("o:Version", nrxxmlutil.version_number_to_xml(props.version))

    builder.end_element()  # o:DocumentProperties


def write_custom_properties_wml(props: CustomDocumentProperties, builder: IAnyXmlBuilder, isInsideHtmlComment: bool) -> None:
    if not has_writable_properties(props):
        return

    builder.start_element("o:CustomDocumentProperties")

    for prop in props:
        if is_writable_property(prop):
            write_custom_property_wml(prop, builder, isInsideHtmlComment)

    builder.end_element()  # o:CustomDocumentProperties


def write_custom_property_wml(prop: DocumentProperty, builder: IAnyXmlBuilder, isInsideHtmlComment: bool) -> None:
    builder.start_element(make_property_name_wml(prop.name))

    t = prop.type_
    if t == PropertyType.Boolean:
        builder.write_attribute_string("dt:dt", "boolean")
        builder.write_string("1" if prop.to_bool() else "0")
    elif t == PropertyType.Number:
        builder.write_attribute_string("dt:dt", "float")
        if stringutil.has_chars(prop.link_target):
            builder.write_attribute_string("link", prop.link_target)
        builder.write_string(prop.to_string())
    elif t == PropertyType.Double:
        builder.write_attribute_string("dt:dt", "float")
        if stringutil.has_chars(prop.link_target):
            builder.write_attribute_string("link", prop.link_target)
        builder.write_string(formatterpal.double_to_str(prop.to_double()))
    elif t == PropertyType.String:
        builder.write_attribute_string("dt:dt", "string")
        # Only a text property can be a link target.
        if stringutil.has_chars(prop.link_target):
            builder.write_attribute_string("link", prop.link_target)
        builder.write_string(prepare_string_value(prop.to_string(), isInsideHtmlComment))
    elif t == PropertyType.DateTime:
        builder.write_attribute_string("dt:dt", "dateTime.tz")
        builder.write_string(formatterpal.date_time_to_xml_utc(prop.to_date_time()))
    else:
        raise InvalidOperationException("Unexpected property type.")

    builder.end_element()


def write_no_line_breaks(docPr: DocPr, builder: NrxXmlBuilder, lang: str) -> None:
    if stringutil.has_chars(docPr.NoLineBreaksAfter):
        builder.write_element_with_attributes(
            "w:noLineBreaksAfter",
            "w:lang", lang,
            "w:val", docPr.NoLineBreaksAfter)

    if stringutil.has_chars(docPr.NoLineBreaksBefore):
        builder.write_element_with_attributes(
            "w:noLineBreaksBefore",
            "w:lang", lang,
            "w:val", docPr.NoLineBreaksBefore)


def write_optional_string_element(builder: IAnyXmlBuilder, elementName: str, value: str, isInsideHtmlComment: bool) -> None:
    builder.write_optional_element(elementName, prepare_string_value(value, isInsideHtmlComment))


def write_wml(doc: Document, builder: IAnyXmlBuilder, isInsideHtmlComment: bool) -> None:
    write_built_in_properties_wml(doc.built_in_document_properties, builder, isInsideHtmlComment)
    write_custom_properties_wml(doc.custom_document_properties, builder, isInsideHtmlComment)