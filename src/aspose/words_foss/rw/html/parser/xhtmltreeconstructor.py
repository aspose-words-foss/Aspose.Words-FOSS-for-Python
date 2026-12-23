from __future__ import annotations
import typing
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml import xmlutilpal
    from dotnet.xml import XmlNodeType
    from aspose.words_foss.rw.html.parser.htmlattribute import HtmlAttribute
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
    from aspose.words_foss.rw.html.parser.htmlopenedelementlist import HtmlOpenedElementList
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.rw.html.parser.xhtmlxmlresolver import XhtmlXmlResolver
else:
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    XmlNodeType = _lazy_import(globals(), 'XmlNodeType', 'dotnet.xml', 'XmlNodeType')
    HtmlAttribute = _lazy_import(globals(), 'HtmlAttribute', 'aspose.words_foss.rw.html.parser.htmlattribute', 'HtmlAttribute')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlOpenedElementList = _lazy_import(globals(), 'HtmlOpenedElementList', 'aspose.words_foss.rw.html.parser.htmlopenedelementlist', 'HtmlOpenedElementList')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')
    XhtmlXmlResolver = _lazy_import(globals(), 'XhtmlXmlResolver', 'aspose.words_foss.rw.html.parser.xhtmlxmlresolver', 'XhtmlXmlResolver')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument


class XhtmlTreeConstructor:
    def __init__(self) -> None:
        self.__root_element: HtmlElementNode = None
        self.__opened_elements: HtmlOpenedElementList = HtmlOpenedElementList()
        self.__self_closing_tag: list[str] = [
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source',
    'track', 'wbr', 'script', 'command', 'keygen', 'menuitem',
]

    @staticmethod
    def construct(stream: typing.IO[bytes]) -> "HtmlDocument":
        from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument

        constructor = XhtmlTreeConstructor()
        constructor.run(stream)
        return HtmlDocument(constructor.__root_element, HtmlDocumentMode.Standards)

    @staticmethod
    def create_element(name: str, ns: str, attributes: HtmlAttributeCollection) -> HtmlElementNode:
        return HtmlElementNode(name, ns, attributes)

    def insert_element(self, name: str, ns: str, attributes: HtmlAttributeCollection) -> None:
        element = self.create_element(name, ns, attributes)

        self.insert_into_current_node(element)
        self.__opened_elements.add(element)

    def insert_html_element(self, name: str, ns: str, attributes: HtmlAttributeCollection) -> None:
        self.insert_element(name, ns, attributes)

    def insert_into_current_node(self, node: HtmlNode) -> None:

        current_node = self.__opened_elements.get_last()
        current_node.children.add(node)

    def is_self_closing_tag(self, inputTag: str) -> bool:
        for i in range(len(self.__self_closing_tag)):
            tag = self.__self_closing_tag[i]
            # Ordinal ignore-case comparison: a non-ASCII character matches only itself.
            if len(inputTag) == len(tag) and all(
                a == b or (a.isascii() and b.isascii() and a.upper() == b.upper())
                for a, b in zip(inputTag, tag)
            ):
                return True
        return False

    def process_end_tag(self, name: str, ns: str) -> None:

        popped_element = self.__opened_elements.get_last()
        self.__opened_elements.remove_last()

    def process_start_tag(self, name: str, ns: str, isSelfClosing: bool, attributes: HtmlAttributeCollection) -> None:
        # A XHTML document must have only one root. An XML exception will be thrown by the XML parser otherwise.
        if self.__root_element is None:
            # According to the specification, the first tag in a XHTML document must be 'html' but
            # we don't check this here. HTML reader can resolve it better.
            html_element = self.create_element(name, ns, attributes)
            self.__root_element = html_element
            self.__opened_elements.add(html_element)
        elif not self.__opened_elements.is_empty:
            self.insert_html_element(name, ns, attributes)

        if isSelfClosing:
            self.process_end_tag(name, ns)

    def process_text(self, text: str) -> None:
        # Discard content outside or directly inside HTML node.
        if not self.__opened_elements.is_empty and (self.__opened_elements.get_last().name != "html"):
            text_node = HtmlTextNode(text)
            self.insert_into_current_node(text_node)

    def run(self, stream: typing.IO[bytes]) -> None:
        # Let the parser expand entities for us. Note that support for external entities is turned off,
        # like in Adobe Digital Editions. This is done by specifying a null XML resolver when creating the reader.
        xml_resolver = XhtmlXmlResolver()
        reader = xmlutilpal.create_xml_text_reader(stream, xml_resolver)

        while reader.read():
            node_type = reader.node_type
            xml_resolver.set_current_node_type(node_type)
            if node_type == XmlNodeType.Element:
                attributes = HtmlAttributeCollection()
                if reader.has_attributes:
                    while reader.move_to_next_attribute():
                        attributes.add(HtmlAttribute(reader.name, reader.value))
                reader.move_to_element()
                self.process_start_tag(reader.name, reader.namespace_uri, reader.is_empty_element, attributes)
            elif node_type == XmlNodeType.EndElement:
                self.process_end_tag(reader.name, reader.namespace_uri)
            elif node_type in (
                XmlNodeType.Text,
                XmlNodeType.Whitespace,
                XmlNodeType.CDATA,
                XmlNodeType.SignificantWhitespace,
            ):
                # Currently, we had to replace all CR control characters because HTML parser
                # doesn't handle this character in accordance with parsing HTML documents.
                text = reader.value.replace("\r\n", "\n").replace("\r", "\n")
                self.process_text(text)
            else:
                # Discard other types of nodes.
                pass