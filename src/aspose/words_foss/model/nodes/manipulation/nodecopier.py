from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.navigation.nodetraverser import NodeTraverser
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.nodes.manipulation.nodecopier_partial_part_1 import NodeCopier_partial_part_1
from aspose.words_foss.model.nodes.manipulation.nodecopier_partial_part_2 import NodeCopier_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.parapr import ParaPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')


class NodeCopier(NodeCopier_partial_part_1, NodeCopier_partial_part_2, NodeTraverser):
    __para_frame_attrs: list[int]

    def __init__(self, sourceRange: NodeRange, referenceNode: Node, modifier: INodeModifier, nodeCloningListener: INodeCloningListener, options: NodeCopierOptions) -> None:
        super().__init__(sourceRange)
        self.__reference_node: Node = referenceNode
        self.__modifier: INodeModifier = modifier
        self.__node_cloning_listener: INodeCloningListener = nodeCloningListener
        self.__options: NodeCopierOptions = options
        self.__reference_paragraph_frame_attrs: AttrCollection = None
        self.__top_start_node_ancestor: Node = None
        self.__current_reference_parent_node: CompositeNode = None
        self.__current_reference_node: Node = None
        self.__is_in_last_parent: bool = False
        self.__is_reference_node_separated: bool = False
        self.__is_page_break_inserted: bool = False
        self.__move_to_inline_level: bool = False

        # Whether need to copy from block to inline level.
        start_node = sourceRange.start.node
        self.__move_to_inline_level = (
            self.process_bound_block_annotation_as_inline
            and (referenceNode.node_level == NodeLevel.Inline)
            and (start_node.node_level == NodeLevel.Block)
            and nodeutil.is_cross_structure_annotation(start_node)
        )

        self.__current_reference_node = referenceNode.previous_sibling
        self.__builder: DocumentBuilder = DocumentBuilder(referenceNode.fetch_document())

        reference_paragraph = self.__reference_node.get_ancestor(NodeType.Paragraph)
        paragraph_frame_attrs = NodeCopier.fetch_paragraph_frame_attrs(reference_paragraph)
        if paragraph_frame_attrs.contains_any_key(*ParaPr.FloatingAttrs) or NodeCopier.is_range_within_single_frame(sourceRange):
            self.__reference_paragraph_frame_attrs = paragraph_frame_attrs

    @staticmethod
    def build_frame_attrs() -> list[int]:
        frame_attrs = IntList()
        frame_attrs.add_range(ParaPr.FloatingAttrs)
        frame_attrs.add_range(ParaPr.BorderAttrs)
        return frame_attrs.to_array()

    @classmethod
    def _static_init(cls) -> None:
        cls.__para_frame_attrs = cls.build_frame_attrs()

    @property
    def clone_node(self) -> bool:
        return (self.__options & NodeCopierOptions.CloneNode) != 0

    @staticmethod
    def clone_para_pr_preserve_frame_attrs(paragraph: Paragraph, paraPr: ParaPr) -> None:
        frame_attrs = NodeCopier.fetch_paragraph_frame_attrs(paragraph)
        paragraph.para_pr = attrcollectionextension.clone(paraPr)
        NodeCopier.mirror_frame_attrs(frame_attrs, paragraph.para_pr)

    @overload
    def extract_range_node(self, rangeNode: Node, modifyChildren: bool, /) -> Node: ...
    @overload
    def extract_range_node(self, rangeNode: Node, modifier: INodeModifier, cloningListener: INodeCloningListener, cloneNode: bool, modifyChildren: bool, /) -> Node: ...
    def extract_range_node(self, rangeNode: Node, modifyChildren: bool | INodeModifier, cloningListener: INodeCloningListener = ..., cloneNode: bool = ..., modifyChildren_5: bool = ..., /) -> Node:
        if cloningListener is Ellipsis:
            node = NodeEnumerator.extract_range_node(self, rangeNode, self.__modifier, self.__node_cloning_listener, self.clone_node, modifyChildren)
            if (self.__reference_paragraph_frame_attrs is not None) and (node is not None) and (node.node_type == NodeType.Paragraph):
                paragraph: Paragraph = node
                NodeCopier.mirror_frame_attrs(self.__reference_paragraph_frame_attrs, paragraph.para_pr)
            return node
        return NodeEnumerator.extract_range_node(self, rangeNode, modifyChildren, cloningListener, cloneNode, modifyChildren_5)

    @staticmethod
    def fetch_paragraph_frame_attrs(paragraph: Paragraph) -> AttrCollection:
        attrs: AttrCollection = ParaPr()
        if paragraph is None:
            return attrs

        paragraph.para_pr.mirror_to(attrs, *NodeCopier.__para_frame_attrs)

        for key in NodeCopier.__para_frame_attrs:
            if attrs.contains_key(key):
                continue

            value = paragraph.fetch_para_attr(key)
            default_value = ParaPr.fetch_default_attr(key)
            if value == default_value:
                continue

            attrs.add(key, value)

        return attrs

    @staticmethod
    def get_ancestor_below_building_block(node: Node) -> Node:
        cur = node
        while True:
            if cur.parent_node is None:
                return None

            if cur.parent_node.node_type == NodeType.BuildingBlock:
                return cur

            cur = cur.parent_node

    @property
    def has_current_reference_parent_node(self) -> bool:
        return self.__current_reference_parent_node is not None

    def is_current_reference_valid_for_cross_structure_annotation(self, sourceNode: Node) -> bool:
        return (
            self.__move_to_inline_level
            and (sourceNode.node_level == NodeLevel.Block)
            and nodeutil.is_cross_structure_annotation(sourceNode)
            and (self.__current_reference_node.node_level == NodeLevel.Inline)
        )

    @staticmethod
    def is_range_within_single_frame(range: NodeRange) -> bool:
        last_frame_attrs: AttrCollection = None

        nodes = NodeFinder.find_nodes(range, NodeType.Paragraph)

        start_paragraph = range.start.node.get_ancestor(NodeType.Paragraph)
        if start_paragraph is not None:
            nodes.insert(0, start_paragraph)

        for i, node in enumerate(nodes):
            if i == len(nodes) - 1 and range.end.node.is_ancestor_node(node) and range.end.node.is_first_non_zero_length_child:
                continue

            frame_attrs = NodeCopier.fetch_paragraph_frame_attrs(node)
            if not frame_attrs.contains_any_key(*ParaPr.FloatingAttrs):
                return False

            if last_frame_attrs is not None and not frame_attrs.equals(last_frame_attrs):
                return False

            last_frame_attrs = frame_attrs

        return True

    @staticmethod
    def is_section_break_paragraph(node: Node) -> bool:
        if node.node_type != NodeType.Paragraph:
            return False

        paragraph: Paragraph = node
        return paragraph.is_section_break_paragraph

    @staticmethod
    def mirror_frame_attrs(frameAttrs: AttrCollection, target: AttrCollection) -> None:
        if frameAttrs.contains_any_key(*ParaPr.FloatingAttrs) or target.contains_any_key(*ParaPr.FloatingAttrs):
            frameAttrs.mirror_to(target, *ParaPr.BorderAttrs)
        frameAttrs.mirror_to(target, *ParaPr.FloatingAttrs)

    @staticmethod
    def need_copy_edge_node_ancestor(ancestor: Node) -> bool:
        if ancestor.node_type in (NodeType.Table, NodeType.Shape, NodeType.OfficeMath):
            return True

        return (nodeutil.is_row_level_node(ancestor) or nodeutil.is_cell_level_node(ancestor)) and not nodeutil.is_cross_structure_annotation(ancestor)

    def need_skip_range_node_extract(self, rangeNode: Node) -> bool:
        return ((self.__options & NodeCopierOptions.SkipCrossStructureAnnotations) != 0) and nodeutil.is_cross_structure_annotation(rangeNode)

    def need_to_move_to_inline_level(self) -> bool:
        reference_node = self.__current_reference_node if self.__current_reference_node is not None else self.__reference_node
        return self.__move_to_inline_level and (self.current_node.node_level == NodeLevel.Block) and (reference_node.node_level == NodeLevel.Inline)

    def need_wrap_edge_node_ancestor_by_parent(self, ancestor: Node) -> bool:
        if (ancestor.node_level == NodeLevel.Row) and (self.__reference_node.node_level != NodeLevel.Row):
            return True

        if (ancestor.node_level == NodeLevel.Cell) and (self.__reference_node.node_level != NodeLevel.Cell):
            return True

        if ancestor.node_type == NodeType.OfficeMath:
            office_math: OfficeMath = ancestor
            if not office_math.is_top_level:
                return True

        return False

    @property
    def process_bound_block_annotation_as_inline(self) -> bool:
        return (self.__options & NodeCopierOptions.ProcessBoundBlockAnnotationAsInline) != 0

    @property
    def prolong_range_start_section_headers_footers(self) -> bool:
        return (self.__options & NodeCopierOptions.ProlongRangeStartSectionHeadersFooters) != 0

    def set_start_para_pr(self, startNode: Node) -> None:
        if not self.use_source_start_ancestor_pr:
            return

        if (startNode is None) or (startNode.node_type != NodeType.Paragraph):
            return

        start_paragraph: Paragraph = startNode

        range_start_node = self.range.start.node
        if nodeutil.is_cross_structure_annotation(range_start_node) and (range_start_node.node_level != NodeLevel.Inline):
            source_start_paragraph_node = nodeutil.find_next_paragraph(range_start_node)
        else:
            source_start_paragraph_node = nodeutil.get_ancestor_or_self(range_start_node, NodeType.Paragraph)
        if (source_start_paragraph_node is None) or (source_start_paragraph_node.node_type != NodeType.Paragraph):
            return

        source_start_paragraph: Paragraph = source_start_paragraph_node

        if self.__reference_paragraph_frame_attrs is not None:
            NodeCopier.clone_para_pr_preserve_frame_attrs(start_paragraph, source_start_paragraph.para_pr)
        else:
            start_paragraph.para_pr = attrcollectionextension.clone(source_start_paragraph.para_pr)

        start_paragraph.paragraph_break_run_pr = attrcollectionextension.clone(source_start_paragraph.paragraph_break_run_pr)

    @property
    def use_source_start_ancestor_pr(self) -> bool:
        return (self.__options & NodeCopierOptions.UseSourceStartAncestorPr) != 0

    class TopStartNodeAncestorFinder(NodeTraverser):
        def __init__(self, range: NodeRange) -> None:
            super().__init__(range)
            self.__top_start_node_ancestor: Node = None

        def get_top_start_node_ancestor(self) -> Node:
            self.traverse()
            return self.__top_start_node_ancestor

        def on_end_node_ancestor(self) -> None:
            self.stop_traverse()

        def on_start_node_ancestor(self) -> None:
            self.__top_start_node_ancestor = self.current_node


NodeCopier._static_init()