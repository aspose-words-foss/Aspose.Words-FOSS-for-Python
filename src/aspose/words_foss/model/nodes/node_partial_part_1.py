from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_nodes
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.sections.istory import IStory
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IStory = _lazy_import(globals(), 'IStory', 'aspose.words_foss.model.sections.istory', 'IStory')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.saving.saveoptions import SaveOptions


class Node_partial_part_1:
    def contains(self, position: int) -> bool:
        start = self.get_start()
        end = start + self.get_text_length()
        return (position >= start) and (position < end)

    @staticmethod
    def find_the_last_matching_object(a: 'list[Node]', b: 'list[Node]') -> 'Node':
        last_matching_object = None
        while True:
            if not a or not b:
                raise InvalidOperationException("Stack empty.")
            if a[-1] is not b[-1]:
                break
            last_matching_object = a.pop()
            b.pop()
            if len(a) == 0 or len(b) == 0:
                break
        return last_matching_object

    @property
    def first_meaningful_parent_node(self) -> 'CompositeNode':
        from aspose.words_foss.model.nodes import nodeutil

        parent = self.parent_node
        if nodeutil.is_markup_node(parent) or nodeutil.is_office_math(parent):
            return parent.first_meaningful_parent_node
        return parent

    @property
    def first_non_markup_parent_node(self) -> 'CompositeNode':
        parent = self.parent_node
        while parent is not None and parent.node_type in (NodeType.StructuredDocumentTag, NodeType.SmartTag):
            parent = parent.parent_node
        return parent

    def get_after_document_position(self) -> 'DocumentPosition':
        from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition

        next_sibling = self.next_sibling
        if next_sibling is not None:
            return DocumentPosition.create_position_before(next_sibling)
        return DocumentPosition.create_position_after(self.parent_node)

    @overload
    def get_ancestor(self, ancestorType: type, /) -> 'CompositeNode': ...
    @overload
    def get_ancestor(self, ancestorType: NodeType, /) -> 'CompositeNode': ...
    def get_ancestor(self, ancestorType: 'type | NodeType', /) -> 'CompositeNode':
        if isinstance(ancestorType, NodeType):
            cur_parent = self.parent_node
            while cur_parent is not None:
                if cur_parent.node_type == ancestorType:
                    return cur_parent
                cur_parent = cur_parent.parent_node
            return None
        cur_parent = self.parent_node
        while cur_parent is not None:
            if isinstance(cur_parent, ancestorType):
                return cur_parent
            cur_parent = cur_parent.parent_node
        return None

    def get_ancestor_i_story(self) -> IStory:
        cur_parent = self.parent_node
        while cur_parent is not None:
            if isinstance(cur_parent, IStory):
                return cur_parent
            cur_parent = cur_parent.parent_node
        return None

    @staticmethod
    def get_ancestors(node: 'Node') -> 'list[Node]':
        ancestor_stack = []
        current_node = node
        while current_node is not None:
            ancestor_stack.append(current_node)
            current_node = current_node.parent_node
        return ancestor_stack

    def get_before_document_position(self) -> 'DocumentPosition':
        from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition

        previous_sibling = self.previous_sibling
        if previous_sibling is not None:
            return DocumentPosition.create_position_after(previous_sibling)
        return DocumentPosition.create_position_before(self.parent_node)

    @staticmethod
    def get_common_ancestor(nodeA: 'Node', nodeB: 'Node') -> 'Node':
        if nodeA is nodeB:
            return nodeA
        if nodeA is None or nodeB is None:
            return None
        a_ancestors = Node_partial_part_1.get_ancestors(nodeA)
        b_ancestors = Node_partial_part_1.get_ancestors(nodeB)
        return Node_partial_part_1.find_the_last_matching_object(a_ancestors, b_ancestors)

    def get_end(self) -> int:
        return self.get_start() + self.get_text_length()

    def get_node_from_pos(self, position: int) -> 'Node':
        return self if self.contains(position) else None

    def get_start(self) -> int:
        parent = self.parent_node
        if parent is None:
            return 0
        local_start = 0
        node = parent.first_child
        while node is not self:
            local_start += node.get_text_length()
            node = node.next_sibling
        return parent.get_start() + local_start

    def get_story_ancestor(self, nodeType: NodeType) -> 'Node':
        from aspose.words_foss.model.nodes import nodeutil

        node = self.parent_node
        while node is not None:
            if node.node_type == nodeType:
                return node
            if nodeutil.is_story_node_type(node):
                if nodeType != NodeType.Any:
                    break
                return node
            node = node.parent_node
        return None

    @overload
    def insert_next(self, node: 'Node', /) -> 'Node': ...
    @overload
    def insert_next(self, start: 'Node', end: 'Node', /) -> None: ...
    def insert_next(self, node: 'Node', end: 'Node' = ..., /) -> 'Node | None':
        if end is ...:
            return self.parent_node.insert_after(node, self)
        self.parent_node.insert_after(node, end, self)
        return None

    @overload
    def insert_previous(self, node: 'Node', /) -> 'Node': ...
    @overload
    def insert_previous(self, start: 'Node', end: 'Node', /) -> None: ...
    def insert_previous(self, node: 'Node', end: 'Node' = ..., /) -> 'Node | None':
        if end is ...:
            return self.parent_node.insert_before(node, self)
        self.parent_node.insert_before(node, end, self)
        return None

    def is_above(self, node: 'Node') -> bool:
        return Node_partial_part_1.node_a_is_above_node_b(self, node)

    @property
    def is_removed(self) -> bool:
        return self.get_ancestor(NodeType.Document) is None

    @property
    def next_non_markup_composite_limited(self) -> 'CompositeNode':
        node = self.next_non_markup_node_limited
        while node is not None and not node.is_composite:
            node = node.next_non_markup_node_limited
        return node

    @property
    def next_non_markup_node_limited(self) -> 'Node':
        from aspose.words_foss.model.nodes import nodeutil

        next_non_markup = nodeutil.get_first_non_markup_node_in_depth_first_traverse(self.next_sibling, False)
        if next_non_markup is None:
            # No non-markups nodes found among siblings after the current node and below.
            if nodeutil.is_markup_node(self.parent_node):
                next_non_markup = self.parent_node.next_non_markup_node_limited
        return next_non_markup

    def next_pre_order(self, rootNode: 'Node') -> 'Node':
        # For preorder walking, first try its child.
        # The C# casts this to CompositeNode to read FirstChild.
        composite: 'CompositeNode' = self
        ret_node = composite.first_child if self.is_composite else None

        if ret_node is None:
            # If no child, the next node forward will be the NextSibling of this node
            # or of the first ancestor which has NextSibling.
            ret_node = self
            while ret_node is not None and ret_node is not rootNode and ret_node.next_sibling is None:
                ret_node = ret_node.parent_node

            # Then if such an ancestor exists, set the retNode to its NextSibling.
            if ret_node is not None and ret_node is not rootNode:
                ret_node = ret_node.next_sibling

        # If reached the rootNode, consider having walked through the whole tree.
        if ret_node is rootNode:
            ret_node = None

        return ret_node

    def next_pre_order_of_type(self, rootNode: 'Node', nodeType: NodeType) -> 'Node':
        next_node = self.next_pre_order(rootNode)
        while next_node is not None:
            if next_node.node_type == nodeType:
                return next_node
            next_node = next_node.next_pre_order(rootNode)
        return None

    @staticmethod
    def node_a_is_above_node_b(a: 'Node', b: 'Node') -> bool:
        if a is None or b is None:
            return False

        a_ancestors = Node_partial_part_1.get_ancestors(a)
        b_ancestors = Node_partial_part_1.get_ancestors(b)

        last_common_ancestor = Node_partial_part_1.find_the_last_matching_object(a_ancestors, b_ancestors)

        if last_common_ancestor is None:
            # The nodes are from different trees.
            return False
        elif len(a_ancestors) == 0 or len(b_ancestors) == 0:
            # a is an ancestor of b or vice versa.
            a_is_above_b = len(b_ancestors) > 0
            return a_is_above_b
        else:
            # Whose ancestor is the first in the last common ancestor's children, is above.
            a_ancestor = a_ancestors[-1]
            b_ancestor = b_ancestors[-1]

            for possible_ancestor in last_common_ancestor.get_child_nodes(NodeType.Any, False):
                if possible_ancestor is a_ancestor:
                    return True
                if possible_ancestor is b_ancestor:
                    return False
            # Actually, we should never get here, but the compiler does not know about it.
            return False

    @property
    def node_level(self) -> NodeLevel:
        if _fast_paths.ENABLED:
            level = _fast_nodes.node_level(self)
            if level is not _fast_paths.DECLINED:
                return level
        return self._node_level_port

    @property
    def _node_level_port(self) -> NodeLevel:
        from aspose.words_foss.model.nodes import nodeutil

        node_type = self.node_type
        if node_type == NodeType.Document:
            return NodeLevel.Document
        if node_type == NodeType.Section:
            return NodeLevel.Section
        if node_type in (NodeType.Body, NodeType.HeaderFooter):
            return NodeLevel.SectionStory

        is_inline_level = nodeutil.is_inline_level_node(self)
        is_block_level = nodeutil.is_block_level_node(self)
        is_cell_level = nodeutil.is_cell_level_node(self)
        is_row_level = nodeutil.is_row_level_node(self)
        parent = self.parent_node
        sdt_parent_level = (
            parent.node_level
            if parent is not None and parent.node_type == NodeType.StructuredDocumentTag
            else NodeLevel.Other
        )
        parent_node_type = parent.node_type if parent is not None else NodeType.Null

        if is_row_level and (
            not (is_inline_level or is_block_level or is_cell_level)
            or sdt_parent_level == NodeLevel.Row
            or parent_node_type == NodeType.Table
        ):
            return NodeLevel.Row

        if is_cell_level and (
            not (is_inline_level or is_block_level)
            or sdt_parent_level == NodeLevel.Cell
            or parent_node_type == NodeType.Row
        ):
            return NodeLevel.Cell

        if is_block_level and (
            not is_inline_level
            or sdt_parent_level == NodeLevel.Block
            or (
                parent is not None
                and parent.node_level != NodeLevel.Block
                and sdt_parent_level != NodeLevel.Inline
                and parent_node_type != NodeType.SmartTag
                and parent_node_type != NodeType.OfficeMath
            )
        ):
            return NodeLevel.Block

        if is_inline_level:
            return NodeLevel.Inline

        return NodeLevel.Other

    @staticmethod
    def node_type_to_string(nodeType: NodeType) -> str:
        names = {
            NodeType.Any: "Any",
            NodeType.Document: "Document",
            NodeType.Section: "Section",
            NodeType.Body: "Body",
            NodeType.HeaderFooter: "HeaderFooter",
            NodeType.Table: "Table",
            NodeType.Row: "Row",
            NodeType.Cell: "Cell",
            NodeType.Paragraph: "Paragraph",
            NodeType.BookmarkStart: "BookmarkStart",
            NodeType.BookmarkEnd: "BookmarkEnd",
            NodeType.GroupShape: "GroupShape",
            NodeType.Shape: "Shape",
            NodeType.Comment: "Comment",
            NodeType.Footnote: "Footnote",
            NodeType.Run: "Run",
            NodeType.FieldStart: "FieldStart",
            NodeType.FieldSeparator: "FieldSeparator",
            NodeType.FieldEnd: "FieldEnd",
            NodeType.FormField: "FormField",
            NodeType.SpecialChar: "SpecialChar",
            NodeType.SmartTag: "SmartTag",
            NodeType.StructuredDocumentTag: "StructuredDocumentTag",
            NodeType.StructuredDocumentTagRangeStart: "StructuredDocumentTagRangeStart",
            NodeType.StructuredDocumentTagRangeEnd: "StructuredDocumentTagRangeEnd",
            NodeType.GlossaryDocument: "GlossaryDocument",
            NodeType.BuildingBlock: "BuildingBlock",
            NodeType.CommentRangeStart: "CommentRangeStart",
            NodeType.CommentRangeEnd: "CommentRangeEnd",
            NodeType.MoveFromRangeStart: "MoveFromRangeStart",
            NodeType.MoveFromRangeEnd: "MoveFromRangeEnd",
            NodeType.MoveToRangeStart: "MoveToRangeStart",
            NodeType.MoveToRangeEnd: "MoveToRangeEnd",
            NodeType.EditableRangeStart: "EditableRangeStart",
            NodeType.EditableRangeEnd: "EditableRangeEnd",
            NodeType.OfficeMath: "OfficeMath",
            NodeType.SubDocument: "SubDocument",
            NodeType.System: "System",
            NodeType.Null: "Null",
        }
        return names.get(nodeType, "Unknown node type.")

    @property
    def previous_non_markup_composite_limited(self) -> 'CompositeNode':
        node = self.previous_non_markup_node_limited
        while node is not None and not node.is_composite:
            node = node.previous_non_markup_node_limited
        return node

    @property
    def previous_non_markup_node_limited(self) -> 'Node':
        from aspose.words_foss.model.nodes import nodeutil

        previous_non_markup = nodeutil.get_last_non_markup_node_in_depth_first_traverse(self.previous_sibling, False)
        if previous_non_markup is None:
            # No non-markups nodes found among siblings before the current node and below.
            if nodeutil.is_markup_node(self.parent_node):
                previous_non_markup = self.parent_node.previous_non_markup_node_limited
        return previous_non_markup

    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: 'SaveOptions', /) -> str: ...
    @overload
    def to_string(self) -> str: ...
    def to_string(self, saveFormat: 'SaveFormat | SaveOptions' = ..., /) -> str:
        if saveFormat is ...:
            return f"{self.node_type_to_string(self.node_type)} {self.get_node_id()}".strip()
        from aspose.words_foss.rw.factories import fragmentwriterfactory

        fragment_writer = fragmentwriterfactory.create_fragment_writer(saveFormat)
        return fragment_writer.save_to_string(self)

    def dd(self) -> None:
        pass


from inspect import getattr_static as _static

Node_partial_part_1.get_ancestor = _api.keywords(_static(Node_partial_part_1, 'get_ancestor'), False, [['ancestorType'], ['ancestorType']])
Node_partial_part_1.next_pre_order = _api.keywords(_static(Node_partial_part_1, 'next_pre_order'), False, [['rootNode']])
Node_partial_part_1.node_type_to_string = _api.keywords(_static(Node_partial_part_1, 'node_type_to_string'), True, [['nodeType']])
Node_partial_part_1.to_string = _api.keywords(_static(Node_partial_part_1, 'to_string'), False, [['saveFormat'], ['saveOptions'], []])
