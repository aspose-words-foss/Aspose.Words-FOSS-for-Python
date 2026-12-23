from __future__ import annotations

from typing import Generic, TypeVar

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.inodecollection import INodeCollection
    from aspose.words_foss.model.nodes.node import Node
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

T = TypeVar("T")


class NodeCollectionEnumerator(Generic[T]):
    def __init__(self, nodes: INodeCollection) -> None:
        self.__nodes: INodeCollection = nodes
        self.__prev_node: Node = None
        self.__cur_node: Node = None
        self.reset()

    def __iter__(self):
        return self

    def __next__(self):
        if self.move_next():
            return self.current
        raise StopIteration

    @property
    def current(self) -> T | object:
        if self.__cur_node is self.__nodes.container or self.__cur_node is None:
            raise InvalidOperationException("Invalid position of the enumerator.")
        return self.__cur_node

    def dispose(self) -> None:
        # Nothing to dispose.
        pass

    @staticmethod
    def get_count(collection: INodeCollection) -> int:
        count = 0
        enumerator = NodeCollectionEnumerator(collection)
        try:
            while enumerator.move_next():
                count += 1
        finally:
            enumerator.dispose()
        return count

    def move_next(self) -> bool:
        if self.__cur_node is None:
            return False

        # MoveNext ignores structural changes unless iterating cannot continue.
        # If the current node has been removed, step forward from the previous visited node.
        if self.__cur_node is not self.__nodes.container and self.__cur_node.parent_node is None:
            # mCurNode here may become a node outside the node collection.
            self.__cur_node = self.__prev_node

        # Throw only if iterating cannot be continued.
        if self.__cur_node is not self.__nodes.container and self.__cur_node.parent_node is None:
            raise InvalidOperationException("Document structure was changed.")

        # mCurNode here always becomes a node of the node collection (or None after the end).
        self.__prev_node = self.__nodes.get_next_matching_node(self.__cur_node)
        self.__cur_node = self.__nodes.get_current_node()

        return self.__cur_node is not None

    def reset(self) -> None:
        self.__cur_node = self.__nodes.container

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
