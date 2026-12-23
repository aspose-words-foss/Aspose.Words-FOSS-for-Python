from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class ParagraphTocEntryInfo:
    EmptyTocEntryInfoInstance: ParagraphTocEntryInfo

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, level: int, /) -> None: ...

    @overload
    def __init__(self, level: int, firstNode: Node, lastNode: Node, /) -> None: ...

    @overload
    def __init__(self, level: int, firstNode: Node, lastNode: Node, isLinkedStyleTocEntry: bool, /) -> None: ...

    def __init__(self, level: int = ..., firstNode: Node = ..., lastNode: Node = ..., isLinkedStyleTocEntry: bool = ..., /) -> None:
        is_empty = level is ...
        if is_empty:
            level = 1
        if firstNode is ...:
            firstNode = None
        if lastNode is ...:
            lastNode = None
        if isLinkedStyleTocEntry is ...:
            isLinkedStyleTocEntry = False
        self.__level = level
        self.__first_child = firstNode
        self.__last_child = lastNode
        self.__is_linked_style_toc_entry = isLinkedStyleTocEntry
        self.__is_empty_toc_entry = is_empty

    @property
    def first_child(self) -> Node:
        return self.__first_child

    @property
    def is_empty_toc_entry(self) -> bool:
        return self.__is_empty_toc_entry

    @property
    def is_linked_style_toc_entry(self) -> bool:
        return self.__is_linked_style_toc_entry

    @property
    def last_child(self) -> Node:
        return self.__last_child

    @property
    def level(self) -> int:
        return self.__level


ParagraphTocEntryInfo.EmptyTocEntryInfoInstance = ParagraphTocEntryInfo()