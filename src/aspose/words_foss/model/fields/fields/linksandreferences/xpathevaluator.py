from __future__ import annotations

from typing import overload

from lxml import etree

from aspose.words_foss.model.text import controlchar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml import xmlutilpal
    from dotnet.encoding import StringBuilder
    from dotnet.xml import XmlNodeType
else:
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')

__separator: str = controlchar.SpaceChar


@overload
def accept_xml_node(node: etree._Element | etree._ElementUnicodeResult, /) -> str: ...
@overload
def accept_xml_node(attribute: etree._ElementUnicodeResult, /) -> str: ...
@overload
def accept_xml_node(text: etree._ElementUnicodeResult, /) -> str: ...
@overload
def accept_xml_node(element: etree._Element, /) -> str: ...
def accept_xml_node(node: etree._Element | etree._ElementUnicodeResult, /) -> str:
    if xmlutilpal.is_node_type(node, XmlNodeType.Whitespace):
        return ""

    if xmlutilpal.is_node_type(node, XmlNodeType.Text):
        return str(node)

    if xmlutilpal.is_node_type(node, XmlNodeType.Element):
        builder = StringBuilder()
        previous_child_as_element = None
        for child_node in node.xpath("node()"):
            child_result = accept_xml_node(child_node)
            if not child_result:
                continue

            if previous_child_as_element is not None:
                if xmlutilpal.is_node_type(child_node, XmlNodeType.Element):
                    builder.append(__separator)

                if xmlutilpal.is_node_type(child_node, XmlNodeType.Text) and is_last_child_whitespace(previous_child_as_element):
                    builder.append(__separator)

            builder.append(child_result)

            previous_child_as_element = child_node if xmlutilpal.is_node_type(child_node, XmlNodeType.Element) else None

        return builder.to_string()

    if xmlutilpal.is_node_type(node, XmlNodeType.Attribute):
        return str(node)

    return ""


def evaluate(document: etree._ElementTree, xpath: str, namespaceMappings: str) -> str:

    mappings = extract_namespace_mappings(namespaceMappings)

    try:
        nodes = xmlutilpal.select_nodes(document.getroot(), xpath, mappings)
    except Exception:
        return ""

    builder = StringBuilder()
    for node in nodes:
        builder.append(accept_xml_node(node).strip())
    return builder.to_string()


def extract_namespace_mappings(namespaceMappings: str) -> dict[str, str]:
    if not namespaceMappings:
        return None

    try:
        document = xmlutilpal.load_xml("<root {} />".format(namespaceMappings), False)

        root = document.getroot()

        attributes = [(prefix or "xmlns", uri) for prefix, uri in root.nsmap.items()]
        attributes += [(etree.QName(name).localname, value) for name, value in root.attrib.items()]

        if len(attributes) == 0:
            return None

        result: dict[str, str] = {}

        for local_name, value in attributes:
            # Dictionary.Add throws on a repeated local name; the catch returns null
            if local_name in result:
                return None
            result[local_name] = value

        return result
    except Exception:
        return None


def is_last_child_whitespace(element: etree._Element) -> bool:
    last_children = element.xpath("node()[last()]")

    if len(last_children) == 0:
        return False

    last_child = last_children[0]

    if xmlutilpal.is_node_type(last_child, XmlNodeType.Whitespace):
        return True

    if xmlutilpal.is_node_type(last_child, XmlNodeType.Element):
        return is_last_child_whitespace(last_child)

    return False