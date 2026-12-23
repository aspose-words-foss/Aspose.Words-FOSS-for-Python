from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')


class BookmarkExclusiveNodeRemover(NodeRemover):
    def __init__(self, range: NodeRange, bookmarkName: str) -> None:
        self.__has_bookmark: bool = False
        super().__init__(range, NodeJoinMode.JoinToNextSibling, False)
        self.__bookmark_name: str = bookmarkName

    @property
    def has_bookmark(self) -> bool:
        return self.__has_bookmark

    @has_bookmark.setter
    def has_bookmark(self, value: bool) -> None:
        self.__has_bookmark = value

    @property
    def is_bookmark_end(self) -> bool:
        return (self.current_node.node_type == NodeType.BookmarkEnd
                and self.current_node.name == self.__bookmark_name)

    @property
    def is_bookmark_start(self) -> bool:
        return (self.current_node.node_type == NodeType.BookmarkStart
                and self.current_node.name == self.__bookmark_name)

    def on_non_composite_node(self) -> None:
        if self.is_bookmark_start:
            self.lock_remove()
            super().on_non_composite_node()
            self.has_bookmark = True
        elif self.is_bookmark_end:
            super().on_non_composite_node()
            self.unlock_remove()
        else:
            super().on_non_composite_node()