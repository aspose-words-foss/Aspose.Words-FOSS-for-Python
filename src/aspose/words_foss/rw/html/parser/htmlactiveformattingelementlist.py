from __future__ import annotations
from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class HtmlActiveFormattingElementList:
    __scope_marker: HtmlElementNode = HtmlElementNode("ScopeMarker")

    def __init__(self) -> None:
        self.__elements: list[HtmlElementNode] = []

    def add(self, element: HtmlElementNode) -> None:

        # Maximum number of equal formatting elements that can share one formatting context.
        max_same_element_count = 3
        scope_marker = HtmlActiveFormattingElementList.__scope_marker

        # Search the current formatting context for formatting elements that are equal to the element being added.
        # Count such elements and find the oldest one.
        same_element_count = 0
        oldest_same_element = None
        element_index = len(self.__elements) - 1
        while (element_index >= 0
               and self.__elements[element_index] is not scope_marker
               and same_element_count < max_same_element_count):
            existing_element = self.__elements[element_index]
            same = (existing_element.name == element.name
                    and existing_element.namespace == element.namespace
                    and existing_element.attributes.equals(element.attributes))
            if same:
                same_element_count += 1
                oldest_same_element = existing_element
            element_index -= 1

        # If the current formatting context contains too many formatting elements that are equal to the element
        # being added, remove the oldest such element.
        if same_element_count >= max_same_element_count:
            self.__elements.remove(oldest_same_element)

        self.__elements.append(element)

    def close_current_scope(self) -> None:
        scope_marker = HtmlActiveFormattingElementList.__scope_marker
        last_marker_index = -1
        for i in range(len(self.__elements) - 1, -1, -1):
            if self.__elements[i] == scope_marker:
                last_marker_index = i
                break
        if last_marker_index >= 0:
            del self.__elements[last_marker_index:]
        else:
            self.__elements.clear()

    @property
    def count(self) -> int:
        return len(self.__elements)

    def find_in_current_scope(self, elementName: str) -> HtmlElementNode:
        scope_marker = HtmlActiveFormattingElementList.__scope_marker
        i = len(self.__elements) - 1
        while i >= 0 and self.__elements[i] is not scope_marker:
            element = self.__elements[i]
            if element.name == elementName:
                return element
            i -= 1
        return None

    def index_of(self, element: HtmlElementNode) -> int:
        if element in self.__elements:
            return self.__elements.index(element)
        return -1

    def insert(self, index: int, element: HtmlElementNode) -> None:
        if not (0 <= index <= len(self.__elements)):
            raise ArgumentOutOfRangeException(
                "index",
                "Index must be less than or equal to the size of the collection.")
        self.__elements.insert(index, element)

    def open_new_scope(self) -> None:
        self.__elements.append(HtmlActiveFormattingElementList.__scope_marker)

    def remove(self, element: HtmlElementNode) -> None:
        if element in self.__elements:
            self.__elements.remove(element)

    def replace(self, index: int, element: HtmlElementNode) -> None:
        if not (0 <= index < len(self.__elements)):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.")
        self.__elements[index] = element

    def __getitem__(self, index: int) -> HtmlElementNode:
        if not (0 <= index < len(self.__elements)):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.")
        element = self.__elements[index]
        return None if element is HtmlActiveFormattingElementList.__scope_marker else element