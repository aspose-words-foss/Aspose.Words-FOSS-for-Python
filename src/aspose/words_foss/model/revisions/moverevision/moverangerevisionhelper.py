from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import annotationutil
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
    from aspose.words_foss.model.revisions.moverevision.moverange import MoveRange
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.rangebound import RangeBound
else:
    annotationutil = _lazy_import(globals(), 'annotationutil', 'aspose.words_foss.model.nodes', 'annotationutil')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IMoveTrackableNode = _lazy_import(globals(), 'IMoveTrackableNode', 'aspose.words_foss.model.revisions.imovetrackablenode', 'IMoveTrackableNode')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    RangeBound = _lazy_import(globals(), 'RangeBound', 'aspose.words_foss.model.nodes.rangebound', 'RangeBound')


class MoveRangeRevisionHelper:
    def __init__(self, range: MoveRange) -> None:
        self.__range = range
        bound = annotationutil.get_annotation_range_bound(range.start, True)
        self.__start_bound: RangeBound = bound if bound is not None else RangeBound(range.start, True)
        bound = annotationutil.get_annotation_range_bound(range.end, False)
        self.__end_bound: RangeBound = bound if bound is not None else RangeBound(range.end, True)
        self.calc_bound_nodes()

    def calc_bound_nodes(self) -> None:
        self.start_node = self.get_start_node_internal()
        self.end_node = self.get_end_node_internal()
        start = self.start_node
        end = self.end_node

        # Move start/end up to be in same node level.
        if start is not end:
            ancestor = Node.get_common_ancestor(start, end)
            if ancestor is None:
                raise InvalidOperationException("Wrong move range.")

            if start is not ancestor:
                while start.parent_node is not ancestor:
                    start = start.parent_node

            if end is not ancestor:
                while end.parent_node is not ancestor:
                    end = end.parent_node

        # If range start is last child of 'start', move 'start' to the next node.
        if self.start_node.is_ancestor_node(start) and (end is not start) and not self.contains_move_revision(start):
            node = self.start_node
            while ((node is not start)
                   and (node.next_non_annotation_sibling is None)
                   # Do not exclude a paragraph from the range if it has move revision of the same type.
                   and ((node.parent_node.node_type != NodeType.Paragraph)
                        or not self.has_move_revision(node.parent_node))):
                node = node.parent_node

            if node is start:
                start = start.next_sibling

        # If range end is first child of 'end', move 'end' to the previous node.
        if self.end_node.is_ancestor_node(end) and (end is not start) and not self.contains_move_revision(end):
            node = self.end_node
            while (node is not end) and (node.previous_non_annotation_sibling is None):
                node = node.parent_node

            if node is end:
                end = end.previous_sibling

        # Skip annotations.
        node = start
        while nodeutil.is_cross_structure_annotation(node) and (node is not end):
            node = node.next_sibling

        if node is not end:
            start = node

        # Skip annotations.
        node = end
        while nodeutil.is_cross_structure_annotation(node) and (node is not start):
            node = node.previous_sibling

        if node is not start:
            end = node

        self.top_start_node = start
        self.top_end_node = end
        self.range_parent = start.parent_node

        # Fix start/end nodes if outside of top nodes.
        if self.start_node.is_above(self.top_start_node):
            self.start_node = self.top_start_node
            # Move start to deepest child since start/end nodes are in order from deepest child to parents.
            while self.start_node.is_composite and self.start_node.has_child_nodes:
                self.start_node = self.start_node.first_child

        if (not nodeutil.is_ancestor_or_self(self.end_node, self.top_end_node)
                and self.top_end_node.is_above(self.end_node)):
            self.end_node = self.top_end_node

    @property
    def can_nest_inline_sdts(self) -> bool:
        return self.is_inside_sdt

    def contains_move_revision(self, node: Node) -> bool:
        if self.has_move_revision(node):
            return True

        if not node.is_composite:
            return False

        for child in node:
            if self.contains_move_revision(child):
                return True

        return False

    @property
    def end_node(self) -> Node:
        return self.__end_node

    @end_node.setter
    def end_node(self, value: Node) -> None:
        self.__end_node = value

    def get_end_node_internal(self) -> Node:
        if self.__end_bound.displacing_node is None:
            node = self.__end_bound.node
            if self.__end_bound.is_node_included or nodeutil.is_cross_structure_annotation(node):
                return node

            while (node is not None) and (node.previous_sibling is None):
                node = node.parent_node

            return node.previous_sibling if node is not None else self.__end_bound.node

        # Do not include displacing SDT, if range end bound is begin of the SDT.
        if self.__end_bound.is_annotation_a_child_of_sdt:
            is_sdt_included = self.__end_bound.displaced_by_type == DisplacedByType.Next
        else:
            is_sdt_included = self.__end_bound.displaced_by_type == DisplacedByType.Prev

        return self.__end_bound.displacing_node if is_sdt_included else self.__end_bound.displaced_annotation

    def get_start_node_internal(self) -> Node:
        if self.__start_bound.displacing_node is None:
            node = self.__start_bound.node
            if self.__start_bound.is_node_included or nodeutil.is_cross_structure_annotation(node):
                return node

            while (node is not None) and (node.next_sibling is None):
                node = node.parent_node

            return node.next_sibling if node is not None else self.__start_bound.node

        # Do not include displacing SDT, if range start bound is end of the SDT.
        if self.__start_bound.is_annotation_a_child_of_sdt:
            is_sdt_included = self.__start_bound.displaced_by_type == DisplacedByType.Prev
        else:
            is_sdt_included = self.__start_bound.displaced_by_type == DisplacedByType.Next

        return self.__start_bound.displacing_node if is_sdt_included else self.__start_bound.displaced_annotation

    def has_move_revision(self, node: Node) -> bool:
        if not isinstance(node, IMoveTrackableNode):
            return False

        revision = node.move_to_revision if self.is_move_to else node.move_from_revision

        return revision is not None

    def is_first_sdt(self, sdt: StructuredDocumentTag) -> bool:
        if self.top_start_node.node_type != NodeType.StructuredDocumentTag:
            return False

        while ((sdt is not None)
               and (sdt is not self.top_start_node)
               and ((sdt.previous_non_annotation_sibling is None)
                    or (self.range.start.next_non_annotation_sibling is sdt)
                    or self.range.start.is_ancestor_node(sdt))
               and (sdt.parent_node.node_type == NodeType.StructuredDocumentTag)
               and ((not sdt.is_above(self.range.start)) or self.range.start.is_ancestor_node(sdt))):
            sdt = sdt.parent_node

        return sdt is self.top_start_node

    @property
    def is_first_sdt_preserved(self) -> bool:
        if self.is_middle_sdt_preserved:
            return True
        if not self.is_range_start_in_first_sdt:
            return False

        return ((not self.is_range_end_displaced)
                or self.is_range_end_in_last_sdt
                or (not self.is_inside_sdt))

    @property
    def is_inside_sdt(self) -> bool:
        return self.range_parent.node_type == NodeType.StructuredDocumentTag

    def is_last_paragraph(self, para: Paragraph) -> bool:
        if self.top_end_node is para:
            return True
        if not self.top_end_node.is_composite:
            return False

        paragraphs = self.top_end_node.get_child_nodes(NodeType.Paragraph, True).to_node_list()
        for node in reversed(paragraphs):
            if node.is_above(self.range.end):
                return node is para

        return False

    @property
    def is_last_paragraph_preserved(self) -> bool:
        if self.is_middle_paragraph_preserved:
            return True

        # May be preserved only if it is a child of the last SDT.
        return (self.top_end_node.node_type == NodeType.StructuredDocumentTag) and self.is_range_end_displaced

    def is_last_sdt(self, sdt: StructuredDocumentTag) -> bool:
        if self.top_end_node.node_type != NodeType.StructuredDocumentTag:
            return False

        while ((sdt is not None)
               and (sdt is not self.top_end_node)
               and (sdt.parent_node.node_type == NodeType.StructuredDocumentTag)
               and ((sdt.next_non_annotation_sibling is None)
                    or (self.range.end.previous_non_annotation_sibling is sdt)
                    or self.range.end.is_ancestor_node(sdt))
               and sdt.is_above(self.range.end)):
            sdt = sdt.parent_node

        return sdt is self.top_end_node

    @property
    def is_last_sdt_nested_in_first(self) -> bool:
        return self.is_range_start_in_first_sdt and self.is_range_end_displaced and self.is_range_end_in_last_sdt

    @property
    def is_last_sdt_preserved(self) -> bool:
        if self.is_middle_sdt_preserved:
            return True

        if self.is_range_end_displaced and self.is_range_end_in_last_sdt:
            return True

        if (not self.is_range_end_in_last_sdt) and self.range.end.is_ancestor_node(self.top_end_node):
            return True

        return False

    @property
    def is_middle_paragraph_preserved(self) -> bool:
        return self.is_inside_sdt and self.is_range_end_displaced and (not self.is_range_end_in_last_sdt)

    @property
    def is_middle_sdt_preserved(self) -> bool:
        return self.is_inside_sdt and self.is_range_end_displaced and (not self.is_range_end_in_last_sdt)

    @property
    def is_move_to(self) -> bool:
        return self.range.is_move_to

    @property
    def is_non_revised_node_preserved(self) -> bool:
        return self.is_middle_paragraph_preserved and self.is_middle_sdt_preserved

    @property
    def is_range_end_displaced(self) -> bool:
        return self.__end_bound.displacing_node is self.top_end_node

    @property
    def is_range_end_in_last_sdt(self) -> bool:
        if self.top_end_node.node_type != NodeType.StructuredDocumentTag:
            return False

        if not self.range.end.is_ancestor_node(self.top_end_node):
            return False

        if self.range.end.parent_node.node_type == NodeType.StructuredDocumentTag:
            return True

        if self.range.end.displaced_by == DisplacedByType.Next:
            return True

        return False

    @property
    def is_range_start_in_first_sdt(self) -> bool:
        if self.top_start_node.node_type != NodeType.StructuredDocumentTag:
            return False

        if not self.range.start.is_ancestor_node(self.top_start_node):
            return False

        if self.range.start.parent_node.node_type != NodeType.StructuredDocumentTag:
            return False

        return True

    @property
    def range(self) -> MoveRange:
        return self.__range

    @property
    def range_parent(self) -> CompositeNode:
        return self.__range_parent

    @range_parent.setter
    def range_parent(self, value: CompositeNode) -> None:
        self.__range_parent = value

    @property
    def start_node(self) -> Node:
        return self.__start_node

    @start_node.setter
    def start_node(self, value: Node) -> None:
        self.__start_node = value

    @property
    def top_end_node(self) -> Node:
        return self.__top_end_node

    @top_end_node.setter
    def top_end_node(self, value: Node) -> None:
        self.__top_end_node = value

    @property
    def top_start_node(self) -> Node:
        return self.__top_start_node

    @top_start_node.setter
    def top_start_node(self, value: Node) -> None:
        self.__top_start_node = value