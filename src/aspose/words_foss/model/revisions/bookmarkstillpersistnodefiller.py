from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')


class BookmarksTillPersistNodeFiller:
    def __init__(self, doc: DocumentBase, context: RevisionHandlingContext) -> None:
        self.__document: DocumentBase = doc
        self.__context: RevisionHandlingContext = context
        self.__bookmarks: dict[Node, Node] = {}

    def fill_bookmarks(self) -> dict[Node, Node]:
        self.__bookmarks = {}
        self.fill_bookmarks_for_node(self.__document, False)
        return self.__bookmarks

    def fill_bookmarks_for_node(self, node: CompositeNode, isNodeDeleted: bool) -> bool:
        from aspose.words_foss.model.revisions.bookmarkdeleter import BookmarkDeleter

        first = True
        cur_child = node.first_child
        while cur_child is not None:
            if not isNodeDeleted and BookmarkDeleter.is_bookmark_target_node(cur_child):
                if not self.__context.is_deleting_node(cur_child):
                    if first:
                        # First node of document is not deleted: should not delete bookmarks
                        self.__bookmarks.clear()
                    return False
                first = False

            if isinstance(cur_child, CompositeNode):
                if not self.fill_bookmarks_for_node(
                        cur_child, isNodeDeleted or self.__context.is_deleting_node(cur_child)):
                    return False
            elif cur_child.node_type == NodeType.BookmarkStart:
                self.__bookmarks[cur_child] = None
            elif cur_child.node_type == NodeType.BookmarkEnd:
                start = self.find_bookmark_start(self.__bookmarks, cur_child)
                if start is not None:
                    self.__bookmarks[start] = cur_child

            cur_child = cur_child.next_sibling
        return True

    @staticmethod
    def find_bookmark_start(bookmarkStartToBookmarkEnd: dict[Node, Node], bookmarkEnd: BookmarkEnd) -> Node:
        # Every key is a BookmarkStart node, added only when its node_type is BookmarkStart.
        for node in bookmarkStartToBookmarkEnd.keys():
            if stringutil.equals_ignore_case(node.name, bookmarkEnd.name):
                return node
        return None