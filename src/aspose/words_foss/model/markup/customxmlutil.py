from __future__ import annotations
from lxml import etree

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml import xmlutilpal
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')

__partner_controls_namespace: str = "http://schemas.microsoft.com/office/infopath/2007/PartnerControls"


def _inner_text(node) -> str:
    if isinstance(node, str):
        return str(node)
    if not isinstance(node.tag, str):
        return node.text or ""
    return "".join(node.itertext())


def _namespace_uri(node) -> str:
    name = node.attrname if isinstance(node, str) else node.tag
    return (etree.QName(name).namespace or "") if isinstance(name, str) else ""


def create_mapped_xml_node(xpath: str, prefixMappings: str) -> list[etree._Element]:
    temp_stream = MemoryStream()
    xml_builder = AnyXmlBuilder(temp_stream, True)

    namespaces = prefix_mappings_as_dictionary(prefixMappings)
    path_parts = xpath.split("/")

    xml_builder.start_document()
    for path_part in path_parts:
        if not path_part:
            continue

        xml_builder.start_element(parse_element_name(path_part))

        xmlns = parse_namespace(path_part, namespaces)

        if xmlns:
            xml_builder.write_attribute_string("xmlns", xmlns)

    path_parts.reverse()
    for element in path_parts:
        if not element:
            continue

        xml_builder.end_element(parse_element_name(element))

    xml_builder.end_document()
    temp_stream.position = 0

    xml_doc = xmlutilpal.load_xml(temp_stream, True)
    xml_nodes = xmlutilpal.select_nodes(xml_doc.getroot(), xpath, namespaces)

    return xml_nodes


def extract_xml_nodes(xmlData: list[int], xPath: str, prefixMappings: str, storeItemId: str, ctx: XmlMappingContext) -> list[etree._Element]:
    xml_nodes = []
    try:
        xml_doc = get_xml_document_and_place_it_to_cache(xmlData, storeItemId, ctx)

        # WORDSJAVA-925 fixed for java only: CustomXmlNodesCache demands 2Gb heap to save docx to doc.
        # The cache is not used in java now.
        if (ctx is not None) and ctx.contains_x_path(storeItemId, xPath):
            return ctx.get(storeItemId, xPath)

        namespaces = prefix_mappings_as_dictionary(prefixMappings)

        xml_nodes = xmlutilpal.select_nodes(xml_doc.getroot(), xPath, namespaces)
        # andrnosk: WORDSNET-9940 Word extracts value if ng at first root element.
        if (len(xml_nodes) == 0) and not xPath.startswith("/"):
            xml_nodes = xmlutilpal.select_nodes(xml_doc.getroot(), "/" + xPath, namespaces)

        # AM. Word extracts TermInfo/TermName element if Terms element was selected.
        # I don't fully understand this logic, seems to be some predefined XML element.
        if is_partner_controls_namespace(xml_nodes):
            partner_controls_prefix = ""
            # Look for ParentControl namespace prefix.
            for entry_key, entry_value in namespaces.items():
                if __partner_controls_namespace == entry_value:
                    partner_controls_prefix = entry_key
                    break

            partner_controls_x_path = "{0}/{1}:TermInfo/{1}:TermName".format(xPath, partner_controls_prefix)
            xml_nodes = xmlutilpal.select_nodes(xml_doc.getroot(), partner_controls_x_path, namespaces)

        if ctx is not None:
            ctx.add(storeItemId, xPath, xml_nodes)
        return xml_nodes
    except Exception:
        # Do not throw in case invalid XPath.
        pass

    return xml_nodes


def get_overall_inner_text(xmlNodes: list[etree._Element]) -> str:
    if len(xmlNodes) == 0:
        return ""

    if not is_partner_controls_namespace(xmlNodes):
        return _inner_text(xmlNodes[0])

    sb = StringBuilder()

    length = len(xmlNodes)
    for i in range(length):
        sb.append(_inner_text(xmlNodes[i]))
        if i != length - 1:
            sb.append("; ")

    return sb.to_string()


def get_xml_document_and_place_it_to_cache(xmlData: list[int], storeItemId: str, ctx: XmlMappingContext) -> etree._ElementTree:
    # Look for cached XmlDocument.
    if (ctx is not None) and ctx.contains_xml_document(storeItemId):
        return ctx.get(storeItemId)

    xml_doc = xmlutilpal.load_xml(MemoryStream(xmlData), True)

    if ctx is not None:
        ctx.add(storeItemId, xml_doc)

    return xml_doc


def is_partner_controls_namespace(xmlNodes: list[etree._Element]) -> bool:
    return (len(xmlNodes) > 0) and (_namespace_uri(xmlNodes[0]) == __partner_controls_namespace)


def parse_element_name(pathPart: str) -> str:
    element_name = ""

    # Extract element name.
    if ":" in pathPart:
        element_name = pathPart.split(":")[1]

    # Remove possible iterator.
    if "[" in element_name:
        element_name = element_name.split("[")[0]

    return element_name


def parse_namespace(pathPart: str, namespaces: dict[str, str]) -> str:
    ns = ""

    if ":" in pathPart:
        ns = pathPart.split(":")[0]

    if ns in namespaces:
        return namespaces[ns]
    else:
        return ""


def prefix_mappings_as_dictionary(prefixMappings: str) -> dict[str, str]:
    # Speed.
    if not stringutil.has_chars(prefixMappings):
        return None

    # AM. It's kind of trick here. I don't want to parse mapping manually and
    # construct fake XML document with such mapping. XmlReader does the rest.
    xml_mapping = AnyXmlReader(
        "<?xml version='1.0' encoding='utf-8' standalone='yes'?>" + "<map " + prefixMappings + "/>", None)

    result: dict[str, str] = {}
    xml_mapping.move_to_element()

    # Do not ignore xmlns prefix.
    while xml_mapping.move_to_next_attribute(False):
        key = xml_mapping.local_name
        if key in result:
            raise ArgumentException("An item with the same key has already been added. Key: " + key)
        result[key] = xml_mapping.value

    return result