from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')


class BookmarkMover:
    def __init__(self, doc: DocumentBase, context: RevisionHandlingContext) -> None:
        self.__document: DocumentBase = doc
        self.__context: RevisionHandlingContext = context

    @staticmethod
    def can_insert_bookmark_start(destinationNode: CompositeNode) -> bool:
        return destinationNode.node_level == NodeLevel.Block

    @staticmethod
    def contains_bookmark_start(nodes: list[Node], endIndex: int, bookmarkName: str) -> bool:
        for i in range(0, endIndex + 1):
            if (nodes[i].node_type == NodeType.BookmarkStart
                    and stringutil.equals_ignore_case(nodes[i].name, bookmarkName)):
                return True

        return False

    def move_from_deleting_nodes(self) -> None:
        self.move_from_deleting_nodes_core(self.__document, False, [])

    def move_from_deleting_nodes_core(self, node: CompositeNode, isNodeDeleted: bool, bookmarkNodesToMove: list[Node]) -> None:
        if not isNodeDeleted:
            BookmarkMover.move_nodes_if_allowed_to(node, node.first_child, bookmarkNodesToMove)

        cur_child = node.first_child
        while cur_child is not None:
            next_child = cur_child.next_sibling

            if isinstance(cur_child, CompositeNode):
                child = cur_child
                self.move_from_deleting_nodes_core(
                    child,
                    isNodeDeleted or self.__context.is_deleting_node(child),
                    bookmarkNodesToMove)

                if not isNodeDeleted:
                    BookmarkMover.move_nodes_if_allowed_to(node, next_child, bookmarkNodesToMove)
            elif isNodeDeleted and (cur_child.node_type == NodeType.BookmarkStart
                                    or cur_child.node_type == NodeType.BookmarkEnd):
                bookmarkNodesToMove.append(cur_child)

            cur_child = next_child

    @staticmethod
    def move_nodes_if_allowed_to(compositeNode: CompositeNode, beforeNode: Node, movingNodes: list[Node]) -> None:
        # Looks like MS Word moves bookmark start nodes to the nearest paragraph. Bookmark end is inserted
        # at any appropriate place. Let's do the same.
        i = 0
        while i < len(movingNodes):
            node = movingNodes[i]
            if (compositeNode.can_insert(node)
                    and ((node.node_type != NodeType.BookmarkStart)
                         or BookmarkMover.can_insert_bookmark_start(compositeNode))
                    and ((node.node_type != NodeType.BookmarkEnd)
                         or not BookmarkMover.contains_bookmark_start(movingNodes, i - 1, node.name))):
                compositeNode.insert_before(node, beforeNode)
                del movingNodes[i]
            else:
                i += 1