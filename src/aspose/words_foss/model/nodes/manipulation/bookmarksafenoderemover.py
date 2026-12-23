from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    IBookmarkNode = _lazy_import(globals(), 'IBookmarkNode', 'aspose.words_foss.model.bookmarks.ibookmarknode', 'IBookmarkNode')


class BookmarkSafeNodeRemover(NodeRemover):
    __bookmark_types: list[NodeType] = [NodeType.BookmarkStart, NodeType.BookmarkEnd]

    def __init__(self, range: NodeRange, joinMode: NodeJoinMode, processBoundBlockAnnotationAsInline: bool) -> None:
        super().__init__(range, joinMode, processBoundBlockAnnotationAsInline)
        self.__incomplete_bookmark_names: HashSetGeneric[str] = HashSetGeneric()

    def add_node_to_remove(self, node: Node) -> None:
        # We need to process possible bookmarks inside composite node being removed.
        if node.is_composite:
            # We will move bookmarks out of the composite node into its parent.
            if node.parent_node is not None:
                composite: CompositeNode = node
                bookmarks = composite.get_child_nodes(self.__bookmark_types, True)
                for i in range(bookmarks.count - 1, -1, -1):
                    bookmark = bookmarks[i]
                    if node.parent_node.can_insert(bookmark):
                        node.insert_next(bookmark)
        else:
            # Remember incomplete bookmark names.
            current = self.current_node
            bookmark = current if isinstance(current, IBookmarkNode) else None
            if bookmark is not None:
                if self.__incomplete_bookmark_names.contains(bookmark.name):
                    self.__incomplete_bookmark_names.remove(bookmark.name)
                else:
                    self.__incomplete_bookmark_names.add(bookmark.name)

        super().add_node_to_remove(node)

    @staticmethod
    def get_neighboring_bookmark(node: Node, name: str, isForward: bool) -> IBookmarkNode:
        sibling = node.next_sibling if isForward else node.previous_sibling
        bookmark = sibling if isinstance(sibling, IBookmarkNode) else None
        while bookmark is not None:
            if bookmark.name == name:
                return bookmark

            current: Node = bookmark
            sibling = current.next_sibling if isForward else current.previous_sibling
            bookmark = sibling if isinstance(sibling, IBookmarkNode) else None

        return None

    def remove_nodes(self) -> None:
        for node in self.nodes_to_remove:
            bookmark = node if isinstance(node, IBookmarkNode) else None
            if bookmark is not None and self.__incomplete_bookmark_names.contains(bookmark.name):
                # If we here, then we are about to remove bookmark that has only either Start, or End node.
                # Word does not allow to remove such incomplete bookmark range. However, there can be situation
                # when missing Start or End is neighboring to the removing Range. In this case Word 'extends'
                # the range and successfully removes both: End and Start.
                if node.node_type == NodeType.BookmarkStart:
                    bookmark_to_remove = BookmarkSafeNodeRemover.get_neighboring_bookmark(
                        self.range.end.node, bookmark.name, True)
                else:
                    bookmark_to_remove = BookmarkSafeNodeRemover.get_neighboring_bookmark(
                        self.range.start.node, bookmark.name, False)

                if bookmark_to_remove is None:
                    continue

                node_to_remove: Node = bookmark_to_remove
                node_to_remove.remove()

            node.remove()