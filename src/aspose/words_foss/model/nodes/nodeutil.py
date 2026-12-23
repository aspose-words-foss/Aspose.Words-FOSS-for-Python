from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
    from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IDisplaceableByCustomXml = _lazy_import(globals(), 'IDisplaceableByCustomXml', 'aspose.words_foss.model.nodes.idisplaceablebycustomxml', 'IDisplaceableByCustomXml')
    IMarkupNode = _lazy_import(globals(), 'IMarkupNode', 'aspose.words_foss.model.markup.imarkupnode', 'IMarkupNode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')


def are_nodes_in_same_story(node1: Node, node2: Node) -> bool:
    return node1.get_story_ancestor(NodeType.Any) is node2.get_story_ancestor(NodeType.Any)


def can_insert_into_markup_node(parentMarkupNode: IMarkupNode, newChild: Node) -> bool:
    # AM. Think we should not allow to insert range start/end into another SDT.
    if (newChild.node_type == NodeType.StructuredDocumentTagRangeStart or
            newChild.node_type == NodeType.StructuredDocumentTagRangeEnd):
        return False

    if isinstance(newChild, IMarkupNode):
        return parentMarkupNode.level_i_markup_node == newChild.level_i_markup_node

    level = parentMarkupNode.level_i_markup_node
    if level == MarkupLevel.Block:
        return is_block_level_node(newChild)
    if level == MarkupLevel.Cell:
        return is_cell_level_node(newChild)
    if level == MarkupLevel.Inline:
        return is_inline_level_node(newChild)
    if level == MarkupLevel.Row:
        return is_row_level_node(newChild)
    return False


def find_child_or_self(node: Node, matcher: NodeMatcher) -> Node:
    if matcher.is_match(node):
        return node

    if node.is_composite:
        for child_node in node.get_child_nodes(NodeType.Any, False):
            found_node = find_child_or_self(child_node, matcher)
            if found_node is not None:
                return found_node

    return None


@overload
def find_next_paragraph(node: Node, /) -> 'Paragraph': ...
@overload
def find_next_paragraph(node: Node, forward: bool, /) -> 'Paragraph': ...
def find_next_paragraph(node: Node, forward: bool = ..., /) -> 'Paragraph':
    if forward is ...:
        forward = True

    get_child_index = 0 if forward else -1

    paragraph = None
    current_level = node
    while True:
        sibling = (current_level.next_non_markup_composite_limited if forward
                   else current_level.previous_non_markup_composite_limited)
        while paragraph is None and sibling is not None:
            if sibling.node_type == NodeType.Paragraph:
                paragraph = sibling
            elif sibling.is_composite:
                paragraph = sibling.get_child(NodeType.Paragraph, get_child_index, True)

            sibling = (sibling.next_non_markup_composite_limited if forward
                       else sibling.previous_non_markup_composite_limited)

        current_level = current_level.first_non_markup_parent_node
        if not try_find_next_paragraph(paragraph, current_level):
            break

    return paragraph


def find_previous_paragraph(node: Node) -> 'Paragraph':
    return find_next_paragraph(node, False)


def get_ancestor_or_self(node: Node, ancestorType: NodeType) -> Node:
    ancestor = node.get_ancestor(ancestorType)
    return ancestor if ancestor is not None else node


def get_depth(node: Node) -> int:
    depth = 0

    while node is not None:
        node = node.parent_node
        depth += 1

    return depth


def get_first_non_markup_node_in_depth_first_traverse(startNode: Node, compositeNodeOnly: bool) -> Node:
    non_markup = None
    current = startNode
    while current is not None and non_markup is None:
        if is_markup_node(current):
            non_markup = (current.first_non_markup_composite_descendant if compositeNodeOnly
                          else current.first_non_markup_descendant)
        else:
            non_markup = current if (not compositeNodeOnly or current.is_composite) else None
        current = current.next_sibling

    return non_markup


def get_last_non_markup_node_in_depth_first_traverse(endNode: Node, compositeNodeOnly: bool) -> Node:
    non_markup = None
    current = endNode
    while current is not None and non_markup is None:
        if is_markup_node(current):
            non_markup = (current.last_non_markup_composite_descendant if compositeNodeOnly
                          else current.last_non_markup_descendant)
        else:
            non_markup = current if (not compositeNodeOnly or current.is_composite) else None
        current = current.previous_sibling

    return non_markup


def get_length(node: Node) -> int:
    node_type = node.node_type
    if node_type == NodeType.Run:
        text = node.get_text()
        length = len(text) + sum(1 for ch in text if ord(ch) > 0xFFFF)
        return length
    if node_type in (
            NodeType.GroupShape, NodeType.Shape,
            NodeType.Section, NodeType.Document, NodeType.HeaderFooter, NodeType.Footnote,
            NodeType.FieldStart, NodeType.FieldSeparator, NodeType.FieldEnd, NodeType.FormField,
            NodeType.Paragraph, NodeType.SpecialChar, NodeType.Table, NodeType.Cell,
            NodeType.Row, NodeType.Comment):
        return 1
    if is_zln(node):
        return 0
    raise ArgumentOutOfRangeException("node", node_type.name)


def get_nesting_level(node: Node) -> int:
    result = 0
    while node is not None:
        if node.node_type == NodeType.Table:
            result += 1

        node = node.parent_node
        if node is not None:
            if node.node_type in (NodeType.Comment, NodeType.Footnote,
                                  NodeType.GroupShape, NodeType.Shape):
                node = None
    return result


def get_node_index(node: Node) -> int:
    if node.parent_node is None:
        return 0

    result = 0
    n = node.parent_node.first_child
    while n is not node:
        result += 1
        n = n.next_sibling
    return result


def get_nth_parent(node: Node, n: int) -> Node:
    while n > 0 and node is not None:
        n -= 1
        node = node.parent_node

    return node


def get_table(node: Node) -> 'Table':
    if node.node_type == NodeType.Table:
        return node
    return node.get_story_ancestor(NodeType.Table)


def get_text_rotation(node: Node) -> float:
    # Text frames inside of a text box are ignored. So we first need to find parent text box
    # and only if it's not present check frame attributes.

    # Word doesn't let you have shapes nested inside a text box, but only inline images.
    # So we really need to get first shape above and check if it's a text box.
    # node<-paragraph<-shape
    text_box = node.get_ancestor(NodeType.Shape)
    # FOSS
    if text_box is not None:
        return 0.0

    # Now check that there is no frame.
    # node<-frame paragraph
    text_frame = node.get_ancestor(NodeType.Paragraph)

    # Shape is inline thus it must have parent paragraph. However it may not have parent when rendered alone.
    if text_frame is None:
        return 0.0

    text_orientation = text_frame.para_pr.frame_text_orientation
    if not text_frame.para_pr.is_floating:
        # Check if node is inside cell.
        cell = node.get_ancestor(NodeType.Cell)
        if cell is None:
            return 0.0
        text_orientation = cell.cell_pr.orientation

    if text_orientation == TextOrientation.Downward:
        return 90.0
    if text_orientation == TextOrientation.Upward:
        return 270.0
    return 0.0


def has_ancestor(node: Node, ancestorType: NodeType) -> bool:
    return node is not get_ancestor_or_self(node, ancestorType)


def has_sdt_node_ignoring_annotations(node: Node, inForwardDirection: bool) -> bool:
    while node is not None:
        if is_structured_document_tag_node(node):
            return True

        if not is_cross_structure_annotation(node):
            break

        node = node.next_sibling if inForwardDirection else node.previous_sibling

    return False


def insert_shape_at_compatible_tree_level(shapeNode: Node, refNode: Node) -> None:
    # Search for node where we can insert newNode.
    while refNode.parent_node is not None:
        if refNode.parent_node.can_insert(shapeNode):
            break

        refNode = refNode.parent_node

    if refNode.parent_node is None:
        raise InvalidOperationException("Parent cannot be null.")

    refNode.insert_next(shapeNode)


def is_ancestor_or_self(node: Node, nodeToCheck: Node) -> bool:
    return (node is nodeToCheck) or node.is_ancestor_node(nodeToCheck)


def is_block_level_node(node: Node) -> bool:
    node_type = node.node_type
    if node_type in (
            NodeType.Paragraph, NodeType.Table,
            NodeType.BookmarkStart, NodeType.BookmarkEnd,
            NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
            NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,
            NodeType.EditableRangeStart, NodeType.EditableRangeEnd):
        return True
    if node_type == NodeType.StructuredDocumentTag:
        return node.level == MarkupLevel.Block
    if node_type == NodeType.System:
        from aspose.words_foss.model.markup.sdt.sdtmarkerstart import SdtMarkerStart
        from aspose.words_foss.model.markup.sdt.sdtmarkerend import SdtMarkerEnd
        return isinstance(node, (SdtMarkerStart, SdtMarkerEnd))
    return False


def is_bookmark_node(node: Node) -> bool:
    return node.node_type == NodeType.BookmarkStart or node.node_type == NodeType.BookmarkEnd


def is_cell_level_node(node: Node) -> bool:
    node_type = node.node_type
    if node_type in (
            NodeType.Cell,
            NodeType.BookmarkStart, NodeType.BookmarkEnd,
            NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
            NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,
            NodeType.EditableRangeStart, NodeType.EditableRangeEnd):
        return True
    if node_type == NodeType.StructuredDocumentTag:
        return node.level == MarkupLevel.Cell
    return False


@overload
def is_cross_structure_annotation(node: Node, /) -> bool: ...
@overload
def is_cross_structure_annotation(nodeType: NodeType, /) -> bool: ...
def is_cross_structure_annotation(node: Node | NodeType, /) -> bool:
    node_type = node if isinstance(node, NodeType) else node.node_type
    return node_type in (
        NodeType.BookmarkStart, NodeType.BookmarkEnd,
        NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
        NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
        NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,
        NodeType.EditableRangeStart, NodeType.EditableRangeEnd,
        NodeType.StructuredDocumentTagRangeStart, NodeType.StructuredDocumentTagRangeEnd)


def is_drawing_object(node: Node) -> bool:
    return node.node_type in (NodeType.Shape, NodeType.GroupShape)


def is_inline_level_node(node: Node) -> bool:
    node_type = node.node_type
    if node_type in (
            NodeType.BookmarkStart, NodeType.BookmarkEnd,

            NodeType.EditableRangeStart, NodeType.EditableRangeEnd,

            NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,

            NodeType.FieldStart, NodeType.FieldSeparator, NodeType.FieldEnd, NodeType.FormField,

            NodeType.Comment, NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
            NodeType.Footnote,

            NodeType.Run, NodeType.SpecialChar,

            NodeType.GroupShape, NodeType.Shape,

            NodeType.SmartTag, NodeType.OfficeMath, NodeType.SubDocument):
        return True
    if node_type == NodeType.System:
        from aspose.words_foss.model.markup.sdt.sdtmarkerstart import SdtMarkerStart
        from aspose.words_foss.model.markup.sdt.sdtmarkerend import SdtMarkerEnd
        return isinstance(node, (SdtMarkerStart, SdtMarkerEnd))
    if node_type == NodeType.StructuredDocumentTag:
        return node.level == MarkupLevel.Inline
    return False


@overload
def is_markup_node(nodeType: NodeType, /) -> bool: ...
@overload
def is_markup_node(node: Node, /) -> bool: ...
def is_markup_node(nodeType: NodeType | Node, /) -> bool:
    if isinstance(nodeType, NodeType):
        return nodeType == NodeType.StructuredDocumentTag or nodeType == NodeType.SmartTag
    return nodeType is not None and is_markup_node(nodeType.node_type)


def is_non_whitespace(node: Node) -> bool:

    if node.node_type == NodeType.Run:
        return not stringutil.contains_only_whitespaces(node.get_text())
    return not is_zln(node)


def is_office_math(node: Node) -> bool:
    return node is not None and node.node_type == NodeType.OfficeMath


def is_row_level_node(node: Node) -> bool:
    node_type = node.node_type
    if node_type in (
            NodeType.Row,
            NodeType.BookmarkStart, NodeType.BookmarkEnd,
            NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
            NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,
            NodeType.EditableRangeStart, NodeType.EditableRangeEnd):
        return True
    if node_type == NodeType.StructuredDocumentTag:
        return node.level == MarkupLevel.Row
    return False


def is_single_paragraph_in_cell(paragraph: 'Paragraph') -> bool:
    from aspose.words_foss.model.tables.cell import Cell

    cell = paragraph.first_non_markup_parent_node
    if not isinstance(cell, Cell):
        return False

    return cell.first_paragraph is paragraph and cell.last_paragraph is paragraph


def is_skip_markup_nodes_in_flat_enumeration(nodeType: NodeType) -> bool:
    return not (nodeType == NodeType.Any or is_markup_node(nodeType))


def is_story_node_type(node: Node) -> bool:
    node_type = node.node_type
    if node_type in (
            NodeType.Document,         # RK This is MF's code. I think it should probably be NodeType.Body.
                                       # MF No it should be Document because we need to skip over bodies to continue movements in main text.
            NodeType.GlossaryDocument,
            NodeType.HeaderFooter,
            NodeType.Footnote,
            NodeType.Comment,
            NodeType.Shape,
            NodeType.GroupShape):
        return True
    if node_type == NodeType.System:       # We lived without it for years. Maybe we do not need that, but it is correct to have it.
        from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
        return isinstance(node, FootnoteSeparator)
    return False


def is_structured_document_tag_node(node: Node) -> bool:
    return node is not None and (
        node.node_type == NodeType.StructuredDocumentTag or
        node.node_type == NodeType.StructuredDocumentTagRangeStart or
        node.node_type == NodeType.StructuredDocumentTagRangeEnd)


def is_whitespace(node: Node) -> bool:
    return not is_non_whitespace(node)


def is_zln(node: Node) -> bool:
    return node.node_type in (
        NodeType.BookmarkStart, NodeType.BookmarkEnd,
        NodeType.CommentRangeStart, NodeType.CommentRangeEnd,
        NodeType.MoveFromRangeStart, NodeType.MoveFromRangeEnd,
        NodeType.MoveToRangeStart, NodeType.MoveToRangeEnd,
        NodeType.EditableRangeStart, NodeType.EditableRangeEnd,
        NodeType.SmartTag, NodeType.StructuredDocumentTag)


def reset_annotation_displacement(node: Node, displacedByType: DisplacedByType, inForwardDirection: bool) -> None:
    from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml as _IDisplaceable  # noqa: F401

    while node is not None and is_cross_structure_annotation(node):
        if isinstance(node, IDisplaceableByCustomXml) and node.displaced_by_custom_xml == displacedByType:
            node.displaced_by_custom_xml = DisplacedByType.Unspecified

        node = node.next_sibling if inForwardDirection else node.previous_sibling


def reset_displaced_annotation_references(sdtNode: Node, areChildNodesPreserved: bool) -> None:
    sdt = sdtNode if isinstance(sdtNode, CompositeNode) else None

    # If there is another SDT after/before the specified sdtNode in DisplacedByCustomXml direction,
    # DisplacedByCustomXml should be preserved. For example, if a bookmark start has DisplacedByType.Next,
    # an after it contains another SDT as the first child, and the SDT is removed using RemoveSelfOnly,
    # the bookmark start will reference the child SDT, and its DisplacedByCustomXml should be preserved.

    # Reset annotations before the SDT, DisplacedByCustomXml of which is DisplacedByType.Next.
    # Skip if there is a child SDT or another SDT after the processing one.
    next_to_start = (sdt.first_child if (sdt is not None and areChildNodesPreserved)
                     else sdtNode.next_sibling)
    if not has_sdt_node_ignoring_annotations(next_to_start, True):
        reset_annotation_displacement(sdtNode.previous_sibling, DisplacedByType.Next, False)

    # Reset annotations after the SDT, DisplacedByCustomXml of which is DisplacedByType.Prev.
    # Skip if there is a child SDT or another SDT before the processing one.
    prev_from_end = (sdt.last_child if (sdt is not None and areChildNodesPreserved)
                     else sdtNode.previous_sibling)
    if not has_sdt_node_ignoring_annotations(prev_from_end, False):
        reset_annotation_displacement(sdtNode.next_sibling, DisplacedByType.Prev, True)

    if sdt is not None:
        # Reset first-child annotations, DisplacedByCustomXml of which is DisplacedByType.Prev.
        # Skip if there is a parent SDT or another SDT before the processing one.
        if (not has_sdt_node_ignoring_annotations(sdt.previous_sibling, False) and
                (sdt.previous_non_annotation_sibling is not None or
                 sdt.parent_node.node_type != NodeType.StructuredDocumentTag)):
            reset_annotation_displacement(sdt.first_child, DisplacedByType.Prev, True)

        # Reset last-child annotations, DisplacedByCustomXml of which is DisplacedByType.Next.
        # Skip if there is a parent SDT or another SDT after the processing one.
        if (not has_sdt_node_ignoring_annotations(sdt.next_sibling, True) and
                (sdt.next_non_annotation_sibling is not None or
                 sdt.parent_node.node_type != NodeType.StructuredDocumentTag)):
            reset_annotation_displacement(sdt.last_child, DisplacedByType.Next, False)


def try_find_next_paragraph(paragraph: Node, currentLevel: Node) -> bool:
    if paragraph is not None:
        return False

    if currentLevel is None:
        return False

    return (is_block_level_node(currentLevel) or
            is_cell_level_node(currentLevel) or
            is_row_level_node(currentLevel))