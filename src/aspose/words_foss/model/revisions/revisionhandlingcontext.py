from __future__ import annotations
from functools import cmp_to_key
from typing import overload

from dotnet.collections import IComparer
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.revisions.moverevision.moverangefinder import MoveRangeFinder
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import is_markup_node
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    MoveRangeFinder = _lazy_import(globals(), 'MoveRangeFinder', 'aspose.words_foss.model.revisions.moverevision.moverangefinder', 'MoveRangeFinder')
    is_markup_node = _lazy_import(globals(), 'is_markup_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_markup_node')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')


class RevisionHandlingContext:
    @overload
    def __init__(self, allRevisions: "list[Revision]", isAcceptance: bool, /) -> None: ...
    @overload
    def __init__(self, isAcceptance: bool, revisionType: RevisionType, /) -> None: ...
    def __init__(self, allRevisions: "list[Revision] | bool", isAcceptance: bool | RevisionType, /) -> None:
        self.__delayed_inlines: list[Node] = []
        self.__delayed_paragraphs: list[Node] = []
        self.__delayed_rows: list[Node] = []
        self.__delayed_cells: list[Node] = []
        self.__delayed_tables: list[Node] = []
        self.__delayed_sdts: list[Node] = []
        self.__sdt_nesting: dict[StructuredDocumentTag, RevisionHandlingContext.ParentSdtInfo] = {}
        self.__inlined_sdts: list[StructuredDocumentTag] = []
        self.__current_node: Node = None
        self.__current_move_range = None
        if isinstance(allRevisions, bool):
            self.__all_revisions = None
            self.__is_single_revision = True
            self.__is_acceptance = allRevisions
            self.__revision_type = isAcceptance
        else:
            self.__all_revisions = allRevisions
            self.__is_single_revision = False
            self.__is_acceptance = isAcceptance
            self.__revision_type = RevisionType(0)

    def add_delayed_node(self, node: Node) -> None:
        # Check whether the node has already been added.
        if self.is_deleting_node(node):
            return

        node_type = node.node_type
        if node_type == NodeType.Paragraph:
            self.__delayed_paragraphs.append(node)
        elif node_type == NodeType.Cell:
            self.__delayed_cells.append(node)
        elif node_type == NodeType.Row:
            self.__delayed_rows.append(node)
        elif node_type == NodeType.Table:
            self.__delayed_tables.append(node)
        elif node_type == NodeType.StructuredDocumentTag:
            self.__delayed_sdts.append(node)
        else:
            if isinstance(node, IInline):
                self.__delayed_inlines.append(node)
            else:
                raise InvalidOperationException("Wrong node type.")

    def add_sdt_nesting(self, parentSdt: StructuredDocumentTag, childSdt: StructuredDocumentTag, canNestInlineSdts: bool) -> None:
        if childSdt in self.__sdt_nesting:
            return

        self.__sdt_nesting[childSdt] = RevisionHandlingContext.ParentSdtInfo(parentSdt, canNestInlineSdts)

    @property
    def all_revisions(self) -> "list[Revision]":
        return self.__all_revisions

    def can_nest_inline_sdts(self, parentSdt: StructuredDocumentTag) -> bool:
        for info in self.__sdt_nesting.values():
            if info.parent_sdt is parentSdt:
                return info.can_nest_inline_sdts

        return False

    def clone(self) -> "RevisionHandlingContext":
        lhs = RevisionHandlingContext(self.__all_revisions, self.__is_acceptance)

        lhs.__delayed_inlines.extend(self.__delayed_inlines)
        lhs.__delayed_paragraphs.extend(self.__delayed_paragraphs)
        lhs.__delayed_cells.extend(self.__delayed_cells)
        lhs.__delayed_rows.extend(self.__delayed_rows)
        lhs.__delayed_tables.extend(self.__delayed_tables)
        lhs.__delayed_sdts.extend(self.__delayed_sdts)

        for key, value in self.__sdt_nesting.items():
            lhs.__sdt_nesting[key] = value
        lhs.__inlined_sdts.extend(self.__inlined_sdts)

        return lhs

    @property
    def current_move_range(self) -> "MoveRange":
        return self.__current_move_range

    @current_move_range.setter
    def current_move_range(self, value: "MoveRange") -> None:
        self.__current_move_range = value

    @property
    def current_node(self) -> Node:
        return self.__current_node

    @current_node.setter
    def current_node(self, value: Node) -> None:
        self.__current_node = value

        # WORDSNET-18519 Comment node can contain move revision.
        trackable = value if isinstance(value, IMoveTrackableNode) else None
        if trackable is not None and (
            trackable.move_from_revision is not None or trackable.move_to_revision is not None
        ):
            self.__current_move_range = MoveRangeFinder.find_move_range(
                value, trackable.move_to_revision is not None
            )
        else:
            self.__current_move_range = None

    @property
    def delayed_cells(self) -> list[Node]:
        return self.__delayed_cells

    @property
    def delayed_inlines(self) -> list[Node]:
        return self.__delayed_inlines

    @property
    def delayed_paragraphs(self) -> list[Node]:
        return self.__delayed_paragraphs

    @property
    def delayed_rows(self) -> list[Node]:
        return self.__delayed_rows

    @property
    def delayed_sdts(self) -> list[Node]:
        return self.__delayed_sdts

    @property
    def delayed_tables(self) -> list[Node]:
        return self.__delayed_tables

    def get_moving_nested_sdts(self, parentSdt: StructuredDocumentTag) -> list[StructuredDocumentTag]:
        result: list[StructuredDocumentTag] = []
        for child_sdt, info in self.__sdt_nesting.items():
            # Skip nodes that are already nested.
            if info.parent_sdt is parentSdt and not child_sdt.is_ancestor_node(parentSdt):
                result.append(child_sdt)

        RevisionHandlingContext.NodeSorter.sort(result)

        return result

    def has_preserved_trackables(self, node: Node, skipMarkups: bool) -> bool:
        if not node.is_composite:
            return False

        current_node = node.first_child

        while current_node is not None:
            if (not (is_markup_node(current_node) and skipMarkups)
                    and isinstance(current_node, ITrackableNode)
                    and not self.is_deleting_node(current_node)):
                return True

            current_node = current_node.next_pre_order(node)

        return False

    @property
    def inlined_sdts(self) -> list[StructuredDocumentTag]:
        return self.__inlined_sdts

    @property
    def is_acceptance(self) -> bool:
        return self.__is_acceptance

    def is_deleting_node(self, node: Node) -> bool:
        node_type = node.node_type
        if node_type == NodeType.Paragraph:
            return node in self.__delayed_paragraphs
        if node_type == NodeType.Cell:
            return node in self.__delayed_cells
        if node_type == NodeType.Row:
            return node in self.__delayed_rows
        if node_type == NodeType.Table:
            return node in self.__delayed_tables
        if node_type == NodeType.StructuredDocumentTag:
            return node in self.__delayed_sdts
        return isinstance(node, IInline) and node in self.__delayed_inlines

    @property
    def is_single_revision(self) -> bool:
        return self.__is_single_revision

    class NodeSorter(IComparer):
        def compare(self, node1: StructuredDocumentTag, node2: StructuredDocumentTag) -> int:
            if node1 is node2:
                return 0

            return -1 if node1.is_above(node2) else 1

        @staticmethod
        def sort(nodeList: list[StructuredDocumentTag]) -> None:
            nodeList.sort(key=cmp_to_key(RevisionHandlingContext.NodeSorter().compare))

    class ParentSdtInfo:
        def __init__(self, parentSdt: StructuredDocumentTag, canNestInlineSdts: bool) -> None:
            self.__parent_sdt = parentSdt
            self.__can_nest_inline_sdts = canNestInlineSdts

        @property
        def can_nest_inline_sdts(self) -> bool:
            return self.__can_nest_inline_sdts

        @property
        def parent_sdt(self) -> StructuredDocumentTag:
            return self.__parent_sdt

    @property
    def parents_for_nested_sdts(self) -> list[StructuredDocumentTag]:
        result: list[StructuredDocumentTag] = []
        for info in self.__sdt_nesting.values():
            if info.parent_sdt not in result:
                result.append(info.parent_sdt)

        return result

    @property
    def revision_type(self) -> RevisionType:
        return self.__revision_type