from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.ilinkedlistnode import ILinkedListNode


class LinkedListState:
    def __init__(self) -> None:
        self.__head: ILinkedListNode = None
        self.__tail: ILinkedListNode = None
        self.__last_index: int = 0

    def get_next_index(self) -> int:
        value = self.__last_index
        self.__last_index = value + 1
        return value

    @property
    def head(self) -> ILinkedListNode:
        return self.__head

    @head.setter
    def head(self, value: ILinkedListNode) -> None:
        self.__head = value

    @property
    def tail(self) -> ILinkedListNode:
        return self.__tail

    @tail.setter
    def tail(self, value: ILinkedListNode) -> None:
        self.__tail = value