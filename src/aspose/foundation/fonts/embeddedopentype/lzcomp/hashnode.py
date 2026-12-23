from __future__ import annotations


class HashNode:
    def __init__(self, index: int, nextNode: HashNode) -> None:
        self.__index: int = index
        self.__next: HashNode = nextNode

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    @property
    def next(self) -> HashNode:
        return self.__next

    @next.setter
    def next(self, value: HashNode) -> None:
        self.__next = value