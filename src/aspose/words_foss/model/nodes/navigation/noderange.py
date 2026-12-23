from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeextractbehavior import NodeExtractBehavior
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes import nodeutil
else:
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')


class NodeRange:
    Void: NodeRange

    @overload
    def __init__(self, start: Node, end: Node, /) -> None: ...

    @overload
    def __init__(self, start: Node, includeStart: bool, end: Node, includeEnd: bool, /) -> None: ...

    @overload
    def __init__(self, start: Node, includeStart: bool, end: Node, includeEnd: bool, bookmarkStart: BookmarkStart, /) -> None: ...

    @overload
    def __init__(self, start: DocumentPosition, end: DocumentPosition, /) -> None: ...

    @overload
    def __init__(self, start: DocumentPosition, end: DocumentPosition, bookmarkStart: BookmarkStart, /) -> None: ...

    def __init__(self, start: Node | DocumentPosition, end: Node | bool | DocumentPosition, bookmarkStart: Node | BookmarkStart = ..., includeEnd: bool = ..., bookmarkStart_5: BookmarkStart = ..., /) -> None:
        if bookmarkStart_5 is not ...:
            self.__init_from_nodes(start, end, bookmarkStart, includeEnd, bookmarkStart_5)
        elif includeEnd is not ...:
            self.__init_from_nodes(start, end, bookmarkStart, includeEnd, None)
        elif bookmarkStart is not ...:
            self.__init_from_positions(start, end, bookmarkStart)
        elif isinstance(start, DocumentPosition):
            self.__init_from_positions(start, end, None)
        else:
            self.__init_from_nodes(start, True, end, True, None)

    def __init_from_nodes(self, start_node: Node, include_start: bool, end_node: Node, include_end: bool, bookmark_start: BookmarkStart | None) -> None:
        start_position = (
            DocumentPosition.create_position_before(start_node)
            if include_start
            else DocumentPosition.create_position_after(start_node)
        )
        end_position = (
            DocumentPosition.create_position_after(end_node)
            if include_end
            else DocumentPosition.create_position_before(end_node)
        )
        self.__init_from_positions(start_position, end_position, bookmark_start)

    def __init_from_positions(self, start: DocumentPosition, end: DocumentPosition, bookmark_start: BookmarkStart | None) -> None:
        self.__start = start
        self.__end = end
        # Satisfy Java final.
        self.__bookmark_table = None
        self.__first_table_column_index = -1
        self.__last_table_column_index = -1

        if bookmark_start is not None and bookmark_start.is_column:
            self.__bookmark_table = bookmark_start.get_ancestor(NodeType.Table)
            if self.__bookmark_table is not None:
                self.__first_table_column_index = bookmark_start.first_column
                self.__last_table_column_index = bookmark_start.last_column

    def accept(self, visitor: DocumentVisitor, modifier: INodeModifier, extractBehavior: NodeExtractBehavior) -> None:
        from aspose.words_foss.model.nodes.navigation.noderangevisitinghelper import NodeRangeVisitingHelper

        with NodeRangeVisitingHelper(self, visitor, modifier, extractBehavior) as helper:
            helper.send_visitor_to_node_range()

    @property
    def bookmark_table(self) -> Node:
        return self.__bookmark_table

    @property
    def document(self) -> DocumentBase:
        if self.is_void:
            return None
        return self.start.node.document

    @property
    def end(self) -> DocumentPosition:
        return self.__end

    @property
    def first_range_node(self) -> Node:
        p = self.start.clone()
        if not self.is_start_included:
            p.move_next(True)
        return p.node

    @property
    def first_table_column_index(self) -> int:
        return self.__first_table_column_index

    def get_common_ancestor(self) -> Node:
        p = self.start.clone()

        ancestor = p.node
        if not self.is_start_included:
            if not p.move_next(True):
                return None

            if p.node is self.end.node and not self.is_end_included:
                return None

            ancestor = p.node

        while p.move_next(True):
            is_end_node = p.node is self.end.node
            if is_end_node and not self.is_end_included:
                break

            # If we moved to parent, its our new ancestor
            if ancestor.parent_node is p.node:
                ancestor = p.node

            if is_end_node:
                break

        return ancestor

    def get_enumerator(self) -> Iterator[Node]:
        from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator

        return NodeEnumerator(self)

    def __iter__(self) -> Iterator[Node]:
        return iter(self.get_enumerator())

    def get_reference_node(self) -> Node:
        end_node = self.end.node

        if self.end.is_start:
            return end_node

        return end_node.next_or_parent

    def get_same_ancestor(self, ancestorType: NodeType) -> CompositeNode:
        start_ancestor = self.start.node.get_ancestor(ancestorType)
        if start_ancestor is None:
            return None

        end_ancestor = self.end.node.get_ancestor(ancestorType)
        if end_ancestor is None:
            return None

        return start_ancestor if start_ancestor is end_ancestor else None

    @property
    def is_empty(self) -> bool:
        # For most nodes, starting and ending on the same position means emptiness.
        if self.end.node.node_type != NodeType.Run:
            return self.start.is_equal(self.end)
        # Run is an exception:
        return self.start.is_same_node(self.end) and (self.start.offset >= self.end.offset or self.start.is_end)

    @property
    def is_end_included(self) -> bool:
        return not self.end.is_start

    def is_in_same_ancestor(self, ancestorType: NodeType) -> bool:
        return self.get_same_ancestor(ancestorType) is not None

    def is_in_same_ancestor_or_self(self, ancestorType: NodeType) -> bool:
        return (
            nodeutil.get_ancestor_or_self(self.start.node, ancestorType)
            is nodeutil.get_ancestor_or_self(self.end.node, ancestorType)
        )

    @property
    def is_same_node(self) -> bool:
        return self.start.is_same_node(self.end)

    @property
    def is_same_parent(self) -> bool:
        return self.start.node.parent_node is self.end.node.parent_node

    @property
    def is_start_included(self) -> bool:
        return not self.start.is_end

    @property
    def is_table_column_bookmark_range(self) -> bool:
        return self.bookmark_table is not None

    @property
    def is_void(self) -> bool:
        return self.start.is_void or self.end.is_void

    def isolate(self) -> Run:
        invalid_position_offset = -1

        result = None

        # Split the starting run.
        is_start_run = self.start.node.node_type == NodeType.Run
        # No need to split the run if the offset points to the end. Nothing is taken from it.
        if is_start_run and not self.start.is_end:
            run = self.start.node

            start_offset = self.start.offset
            result = run.split_before(start_offset)
            # WORDSNET-8573 Reset the length cached in the DocumentPosition instance to prevent NodeRangePosition.IsEof failure.
            self.start.reset_length()
            self.start.move_node_start()

            # Update the end position if it is in the same node.
            if self.is_same_node and self.end.offset != invalid_position_offset:
                self.end.offset -= start_offset

        # Split the ending run.
        is_end_run = self.end.node.node_type == NodeType.Run
        if is_end_run and self.end.offset > 0:
            run = self.end.node
            run.split_after(self.end.offset)
            # WORDSNET-8573 Reset the length cached in the DocumentPosition instance to prevent NodeRangePosition.IsEof failure.
            self.end.reset_length()
            self.end.move_node_end()

        return result

    @property
    def last_table_column_index(self) -> int:
        return self.__last_table_column_index

    def remove(self) -> Node:
        from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover

        self.isolate()

        reference_node = self.get_reference_node()
        NodeRemover.remove(self, NodeJoinMode.JoinToPreviousSibling, False)

        return reference_node

    @property
    def start(self) -> DocumentPosition:
        return self.__start

    def dd(self) -> None:
        for node in self.get_enumerator():
            if node is None:
                continue
            level = -1
            temp = node
            while temp is not None:
                level += 1
                temp = temp.parent_node

    @classmethod
    def _static_init(cls) -> None:
        cls.Void = cls(DocumentPosition.Void, DocumentPosition.Void)


NodeRange._static_init()