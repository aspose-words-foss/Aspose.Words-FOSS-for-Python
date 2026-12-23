from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import listutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
else:
    listutil = _lazy_import(globals(), 'listutil', 'aspose.foundation.base', 'listutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')

_INDEX_OUT_OF_RANGE = "Index was out of range. Must be non-negative and less than the size of the collection."


class HtmlNodeCollection:
    def __init__(self, parent: 'HtmlElementNode') -> None:
        self.__items: list[HtmlNode] = []
        self.__parent: 'HtmlElementNode' = parent
        self.__version: int = 1

    def add(self, node: HtmlNode) -> None:

        # Concatenate text.
        if (isinstance(node, HtmlTextNode) and len(self.__items) > 0
                and isinstance(self.__items[len(self.__items) - 1], HtmlTextNode)):
            last_node = self.__items[len(self.__items) - 1]
            text = last_node.text + node.text
            self.remove(last_node)
            self.add(HtmlTextNode(text))
        # Append node.
        else:
            node.parent = self.__parent

            previous_sibling: HtmlNode | None = None
            if len(self.__items) > 0:
                previous_sibling = self.__items[len(self.__items) - 1]
                previous_sibling.next_sibling = node
            node.previous_sibling = previous_sibling

            node.next_sibling = None

            self.__items.append(node)

        self.__version += 1

    def clear(self) -> None:
        for node in self.__items:
            node.parent = None
            node.previous_sibling = None
            node.next_sibling = None
        self.clear_core()

    def clear_core(self) -> None:
        self.__items.clear()
        self.__version += 1

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[HtmlNode]:
        return iter(self.__items)

    def __iter__(self):
        return iter(self.get_enumerator())

    def index_of(self, node: HtmlNode) -> int:
        for index, item in enumerate(self.__items):
            if item == node:
                return index
        return -1

    def insert(self, index: int, node: HtmlNode) -> None:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException("index", _INDEX_OUT_OF_RANGE)

        # Concatenate with the previous text node.
        if (isinstance(node, HtmlTextNode) and index > 0
                and isinstance(self.__items[index - 1], HtmlTextNode)):
            preceding_text_node = self.__items[index - 1]
            self.remove(preceding_text_node)
            text = preceding_text_node.text + node.text
            self.insert(index - 1, HtmlTextNode(text))
        # Concatenate with the successive text node.
        elif isinstance(node, HtmlTextNode) and isinstance(self.__items[index], HtmlTextNode):
            successive_text_node = self.__items[index]
            self.remove(successive_text_node)
            text = node.text + successive_text_node.text
            self.insert(index, HtmlTextNode(text))
        # No concatenation is required, just insert the node.
        else:
            node.parent = self.__parent

            previous_sibling: HtmlNode | None = None
            if index > 0:
                previous_sibling = self.__items[index - 1]
                previous_sibling.next_sibling = node
            node.previous_sibling = previous_sibling

            node.next_sibling = self.__items[index]
            node.next_sibling.previous_sibling = node

            self.__items.insert(index, node)

        self.__version += 1

    def move_range(self, range: 'HtmlNodeCollection') -> None:
        new_count = len(self.__items) + len(range.__items)
        listutil.ensure_capacity(self.__items, new_count)

        for node in range:
            self.add(node)

        range.clear_core()

    def remove(self, node: HtmlNode) -> None:

        node.parent = None

        if node.previous_sibling is not None:
            node.previous_sibling.next_sibling = node.next_sibling

        if node.next_sibling is not None:
            node.next_sibling.previous_sibling = node.previous_sibling

        node.previous_sibling = None
        node.next_sibling = None

        if node in self.__items:
            self.__items.remove(node)
        self.__version += 1

    @property
    def version(self) -> int:
        return self.__version

    def __getitem__(self, index: int) -> HtmlNode:
        if not 0 <= index < len(self.__items):
            raise ArgumentOutOfRangeException("index", _INDEX_OUT_OF_RANGE)
        return self.__items[index]