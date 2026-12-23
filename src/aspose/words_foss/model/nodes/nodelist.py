from __future__ import annotations

from typing import Any, Iterator

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class NodeList:
    def __init__(self, iterator: Any) -> None:
        self.__iterator: Any = iterator
        self.__cached_nodes: list[Node] = []
        self.__is_all_cached: bool = False

    def cache_until(self, index: int) -> None:
        from aspose.words_foss.model.nodes.documentxpathnavigator import DocumentXPathNavigator

        if self.__is_all_cached:
            return

        while index >= len(self.__cached_nodes):
            if self.__iterator.move_next():
                nav: "DocumentXPathNavigator" = self.__iterator.current
                node = nav.current_node
                if node is not None:
                    self.__cached_nodes.append(node)
            else:
                self.__is_all_cached = True
                break

    @property
    def count(self) -> int:
        self.cache_until(2147483647)
        return len(self.__cached_nodes)

    def get_enumerator(self) -> Iterator[Node]:
        return NodeList.NodeListEnumerator(self)

    def __iter__(self) -> Iterator[Node]:
        return iter(self.get_enumerator())

    def to_array(self) -> list[Node]:
        count = self.count
        result: list[Node] = [None] * count
        for i in range(count):
            result[i] = self[i]
        return result

    def __getitem__(self, index: int) -> Node:
        if index < 0:
            index = self.count + index
            if index < 0:
                return None
        if index >= len(self.__cached_nodes):
            self.cache_until(index)
        if index >= len(self.__cached_nodes):
            return None
        return self.__cached_nodes[index]

    class NodeListEnumerator:
        def __init__(self, nodes: NodeList) -> None:
            self.__nodes: NodeList = nodes
            self.__index: int = -1
            self.__cur_node: Node = None
            self.reset()

        @property
        def current(self) -> Node | object:
            return self.__cur_node

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            self.__index += 1

            # Read one past for delete-node case (this is not my code, later test this case).
            self.__nodes.cache_until(self.__index + 1)

            self.__cur_node = self.__nodes[self.__index]

            return self.__cur_node is not None

        def reset(self) -> None:
            self.__index = -1
            self.__cur_node = None

        def __iter__(self) -> NodeListEnumerator:
            return self

        def __next__(self) -> Node:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()
