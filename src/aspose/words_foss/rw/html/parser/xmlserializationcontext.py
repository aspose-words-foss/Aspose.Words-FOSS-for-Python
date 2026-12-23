from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')


class XmlSerializationContext:
    __xmlns_prefix: str = "xmlns"

    def __init__(self, htmlNode: HtmlNode) -> None:
        self.__ns_prefix_map_stack: list[SortedStringListGeneric[str]] = []
        self.__predefined_ns_prefix_map: SortedStringListGeneric[str] = SortedStringListGeneric(False)

        # Collect namespaces declared in parent elements for the given node.
        element_node = htmlNode.parent
        while element_node is not None:
            XmlSerializationContext.update_ns_prefix_map(self.__predefined_ns_prefix_map, element_node.attributes, False)
            element_node = element_node.parent

        xml_namespace_prefix = "xml"
        if not self.__predefined_ns_prefix_map.contains_key(xml_namespace_prefix):
            self.__predefined_ns_prefix_map.add(xml_namespace_prefix, w3cnamespaces.Xml)

    def add_x_link_namespace_to_context(self) -> None:
        if not self.ns_prefix_map.contains_key("xlink"):
            self.ns_prefix_map.add("xlink", w3cnamespaces.XLink)

    def end_node(self) -> None:
        self.__ns_prefix_map_stack.pop()

    def is_well_formed_name(self, name: str) -> bool:

        colon_char_index = name.find(":")
        if colon_char_index != -1:
            prefix = name[0:colon_char_index]
            if (not stringutil.equals_ordinal_ignore_case(prefix, self.__xmlns_prefix)
                    and not self.ns_prefix_map.contains_key(prefix)):
                return False

        return True

    @property
    def ns_prefix_map(self) -> SortedStringListGeneric[str]:
        return self.__ns_prefix_map_stack[-1]

    def start_node(self, elementNode: 'HtmlElementNode') -> None:
        ns_prefix_map = SortedStringListGeneric(False)
        ns_prefix_map.add_range(
            self.ns_prefix_map if len(self.__ns_prefix_map_stack) != 0 else self.__predefined_ns_prefix_map)
        self.update_ns_prefix_map(ns_prefix_map, elementNode.attributes, True)
        self.__ns_prefix_map_stack.append(ns_prefix_map)

    @staticmethod
    def update_ns_prefix_map(nsPrefixMap: SortedStringListGeneric[str], attributes: 'HtmlAttributeCollection', replaceExisting: bool) -> None:
        xmlns_prefix_with_colon = XmlSerializationContext.__xmlns_prefix + ":"
        for attribute in attributes:
            if not stringutil.equals_ordinal_ignore_case(
                    attribute.name[:len(xmlns_prefix_with_colon)], xmlns_prefix_with_colon):
                continue

            ns_prefix = attribute.name[len(xmlns_prefix_with_colon):]
            if ns_prefix == "":
                continue

            if replaceExisting or not nsPrefixMap.contains_key(ns_prefix):
                nsPrefixMap[ns_prefix] = attribute.value