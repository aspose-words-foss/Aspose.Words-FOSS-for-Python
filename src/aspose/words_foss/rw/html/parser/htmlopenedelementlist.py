from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlOpenedElementList:
    def __init__(self) -> None:
        self.__elements: list[HtmlElementNode] = []

    def add(self, element: HtmlElementNode) -> None:
        self.__elements.append(element)

    def clear(self) -> None:
        self.__elements.clear()

    def contains(self, element: HtmlElementNode) -> bool:
        return element in self.__elements

    @property
    def count(self) -> int:
        return len(self.__elements)

    def get_last(self) -> HtmlElementNode:
        return self.__elements[len(self.__elements) - 1]

    def index_of(self, element: HtmlElementNode) -> int:
        for i in range(len(self.__elements)):
            item = self.__elements[i]
            if item is element or item == element:
                return i
        return -1

    def insert(self, index: int, element: HtmlElementNode) -> None:
        if not 0 <= index <= len(self.__elements):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than or equal to the size of the collection."
            )
        self.__elements.insert(index, element)

    @property
    def is_empty(self) -> bool:
        return len(self.__elements) == 0

    def remove(self, element: HtmlElementNode) -> None:
        if element in self.__elements:
            self.__elements.remove(element)

    def remove_last(self) -> None:
        self.__elements.pop()

    def remove_range(self, startIndex: int) -> None:
        if not 0 <= startIndex < len(self.__elements):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection."
            )
        del self.__elements[startIndex:]

    def __getitem__(self, index: int) -> HtmlElementNode:
        if not 0 <= index < len(self.__elements):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection."
            )
        return self.__elements[index]

    def __setitem__(self, index: int, value: HtmlElementNode) -> None:
        if not 0 <= index < len(self.__elements):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection."
            )
        self.__elements[index] = value