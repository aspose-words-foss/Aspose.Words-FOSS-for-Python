from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.navigation.idocumentpositionlistener import IDocumentPositionListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeextractbehavior import NodeExtractBehavior
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.nodes.nodeutil import is_row_level_node
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')
    NodeExtractBehavior = _lazy_import(globals(), 'NodeExtractBehavior', 'aspose.words_foss.model.nodes.navigation.nodeextractbehavior', 'NodeExtractBehavior')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    is_row_level_node = _lazy_import(globals(), 'is_row_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_row_level_node')


class NodeEnumerator(IDocumentPositionListener):
    @overload
    def __init__(self, range: NodeRange, /) -> None: ...
    @overload
    def __init__(self, range: NodeRange, stopAtInvalidRangeNodes: bool, /) -> None: ...
    def __init__(self, range: NodeRange, stopAtInvalidRangeNodes: bool = ..., /) -> None:
        if stopAtInvalidRangeNodes is ...:
            stopAtInvalidRangeNodes = False
        self.__range = range
        self.__stop_at_invalid_range_nodes: bool = stopAtInvalidRangeNodes
        self.__current_position = None

    def can_stop_at_current_node(self) -> bool:
        return self.__stop_at_invalid_range_nodes or self.is_current_node_valid()

    @property
    def current(self) -> Node | object:
        return self.current_node

    @property
    def current_node(self) -> Node:
        position = self.current_position
        return position.node if position is not None else None

    @property
    def current_position(self) -> DocumentPosition:
        return self.__current_position

    @current_position.setter
    def current_position(self, value: DocumentPosition) -> None:
        self.__current_position = value

    def dispose(self) -> None:
        # Nothing to dispose.
        pass

    def extract_current_node(self, modifier: INodeModifier, behavior: NodeExtractBehavior) -> Node:
        clone_node = self.need_clone_node_on_extract(behavior)
        modify_children = self.need_modify_children_on_extract(behavior)
        return self.extract_range_node(self.current_node, modifier, None, clone_node, modify_children)

    @overload
    def extract_range_node(self, rangeNode: Node, modifier: INodeModifier, cloningListener: INodeCloningListener, cloneNode: bool, modifyChildren: bool, /) -> Node: ...
    @overload
    def extract_range_node(self, rangeNode: Node, cloningListener: INodeCloningListener, cloneNode: bool, cloneChildren: bool, checkValidity: bool, /) -> Node: ...
    def extract_range_node(self, rangeNode: Node, modifier: INodeModifier | INodeCloningListener, cloningListener: INodeCloningListener | bool, cloneNode: bool, modifyChildren: bool, /) -> Node:
        if isinstance(cloningListener, bool):
            # The private form: (rangeNode, cloningListener, cloneNode, cloneChildren, checkValidity).
            listener = modifier
            clone_node = cloningListener
            clone_children = cloneNode
            check_validity = modifyChildren
            if check_validity and not self.is_range_node_valid(rangeNode):
                return None
            if self.need_skip_range_node_extract(rangeNode):
                return None
            # If the node should not be cloned, simply return it. Its descendants are not filtered in this case.
            if not clone_node:
                return rangeNode
            # Otherwise, clone the node with its descendants if needed, performing all of the required checks.
            clone = rangeNode.clone(False, listener)
            if clone_children and rangeNode.is_composite:
                # Do not check validity for descendants, if the parent node is fully valid.
                check_validity = self.is_range_node_partially_valid(rangeNode)
                child = rangeNode.first_child
                while child is not None:
                    child_clone = self.extract_range_node(child, listener, True, True, check_validity)
                    if child_clone is not None:
                        clone.append_child_for_load(child_clone)
                    child = child.next_sibling
            return clone

        # The protected form: (rangeNode, modifier, cloningListener, cloneNode, modifyChildren).
        listener = cloningListener
        node = self.extract_range_node(rangeNode, listener, cloneNode, modifyChildren, True)
        if node is None:
            return None

        if rangeNode.node_type == NodeType.Run:
            start_position = self.range.start
            end_position = self.range.end
            run = node

            start_offset = start_position.offset if self.is_start_node else 0
            text_length = len(run.text.encode("utf-16-le", "surrogatepass")) // 2
            if self.is_end_node:
                end_offset = text_length if end_position.is_end else end_position.offset
            else:
                end_offset = text_length
            cut_length = end_offset - start_offset

            # Cut if needed only.
            if cut_length < text_length:
                node = run.cut_text(start_offset, cut_length, not cloneNode)

        if modifier is not None:
            node = modifier.modify(rangeNode, node, modifyChildren, listener)

        return node

    @staticmethod
    def get_valid_child(node: Node) -> Node:
        if node is None:
            return None
        # If we move down from the section level, we should enter body because earlier we have exited body, too.
        # Section breaks are only allowed in a body.
        if node.node_type == NodeType.HeaderFooter:
            body = node.parent_node.body
            return body.first_child if body is not None else None
        if node.node_type == NodeType.Body:
            body = node
            # If Body is empty, we go to the next node in the hierarchy.
            return body.first_child if body.has_child_nodes else body.next_pre_order(body.document)
        return node

    @staticmethod
    def get_valid_parent(node: Node) -> Node:
        if node is None:
            return None
        return node if node.node_type != NodeType.Body else node.parent_node

    def is_current_node_valid(self) -> bool:
        return self.is_range_node_valid(self.current_node)

    @property
    def is_end_node(self) -> bool:
        return self.range.end.is_same_node(self.current_position)

    def is_eof(self, isByNode: bool) -> bool:
        # If this is not the last node, it is certainly not the end.
        if not self.is_end_node:
            return False

        # If this is the last node and it is not the same as the first node and the end is included, it's EOF.
        if not self.is_start_node and not self.range.is_end_included:
            return True

        # If this is the last node and we move by node, exit.
        if self.current_position.is_end and isByNode:
            return True

        # We may need to stop inside a run.
        if not isByNode and self.current_position.is_equal(self.range.end):
            return True

        return False

    def is_range_node_partially_valid(self, rangeNode: Node) -> bool:
        # If a non-table-column-bookmark range is enumerated then the node is always fully valid.
        if not self.range.is_table_column_bookmark_range:
            return False

        # Only the table of a table column bookmark range being enumerated and its rows are partially valid
        # other nodes are fully valid or fully invalid.
        bookmark_table = self.range.bookmark_table
        return rangeNode is bookmark_table or (
            is_row_level_node(rangeNode)
            and not is_cross_structure_annotation(rangeNode)
            and rangeNode.first_non_markup_parent_node is bookmark_table
        )

    def is_range_node_valid(self, rangeNode: Node) -> bool:
        # If a non-table-column-bookmark range is enumerated then the node is always valid.
        # If the node is the table of a table column bookmark range being enumerated then it is valid.
        if not self.range.is_table_column_bookmark_range or rangeNode is self.range.bookmark_table:
            return True

        # We may deal with nested tables. Let's consider the top nested table in this case as
        # all of its descendants are valid or invalid together with it.
        node = rangeNode
        while True:  # break inside.
            parent_table = node.get_ancestor(NodeType.Table)
            if parent_table is None:
                return False
            if parent_table is self.range.bookmark_table:
                break
            node = parent_table

        # If the node is a row of the table of a table column bookmark range being enumerated then it is valid.
        if node.node_level == NodeLevel.Row:
            return not is_cross_structure_annotation(node)

        # Get a cell of the table of a table column bookmark range being enumerated which is an ancestor of the node and
        # then determine whether it is valid or invalid together with all of its descendants depending on a column index.
        cell_level_node = node if node.node_level == NodeLevel.Cell else node.get_ancestor(NodeType.Cell)
        if cell_level_node is None:
            return False
        # Use parent SDT if the cell inside it.
        while cell_level_node.parent_node.node_level == NodeLevel.Cell:
            cell_level_node = cell_level_node.parent_node

        # Get nearest left cell if node is cross structure annotation.
        is_annotation = is_cross_structure_annotation(cell_level_node)
        if is_annotation:
            cell_level_node = cell_level_node.previous_non_annotation_sibling
            if cell_level_node is None:  # the node is before first column
                return False
        # If the node is annotation, we have moved to cell at left of it. So, end bound column should not be
        # included in check at this case: correct end bound index for it.
        last_valid_column_index = self.range.last_table_column_index - (1 if is_annotation else 0)

        column_index = cell_level_node.parent_node.index_of_child_by_descendant(cell_level_node, True)
        return self.range.first_table_column_index <= column_index <= last_valid_column_index

    @property
    def is_start_node(self) -> bool:
        return self.range.start.is_same_node(self.current_position)

    def move_next(self) -> bool:
        return self.move_to_next_node()

    @overload
    def move_to_next_node(self) -> bool: ...
    @overload
    def move_to_next_node(self, isDeep: bool, /) -> bool: ...
    @overload
    def move_to_next_node(self, isDeep: bool, isByNode: bool, /) -> bool: ...
    def move_to_next_node(self, isDeep: bool = ..., isByNode: bool = ..., /) -> bool:
        if isDeep is ...:
            isDeep = True
        if isByNode is ...:
            isByNode = True

        if self.range.is_void or self.range.is_empty:
            return False

        # First move?
        if self.current_position is None:
            self.current_position = self.range.start.clone()
            if self.range.is_start_included and self.can_stop_at_current_node():
                return True

        if self.is_eof(True):
            return False

        while True:
            old_node = self.current_node
            while True:
                if not self.current_position.move(None, True, isDeep, True, not isByNode, True, self):
                    return False

                if self.is_eof(isByNode):
                    return False

                if not (isByNode and (self.current_position.is_end or self.current_node is old_node)):
                    break

            if self.can_stop_at_current_node():
                break

        return True

    def need_clone_node_on_extract(self, behavior: NodeExtractBehavior) -> bool:
        if behavior == NodeExtractBehavior.ModifyChildrenCloneAll:
            return True
        if behavior == NodeExtractBehavior.DontModifyChildrenCloneRuns:
            return self.current_node.node_type == NodeType.Run
        raise ArgumentOutOfRangeException("behavior")

    @staticmethod
    def need_modify_children_on_extract(behavior: NodeExtractBehavior) -> bool:
        if behavior == NodeExtractBehavior.ModifyChildrenCloneAll:
            return True
        if behavior == NodeExtractBehavior.DontModifyChildrenCloneRuns:
            return False
        raise ArgumentOutOfRangeException("behavior")

    def need_skip_range_node_extract(self, rangeNode: Node) -> bool:
        return False

    def notify_moved(self, movement: DocumentPositionMovement) -> None:
        if movement == DocumentPositionMovement.Above:
            new_node = self.get_valid_parent(self.current_node)
            if new_node is not self.current_node:
                self.current_position = DocumentPosition.create_position_after(new_node)
        elif movement == DocumentPositionMovement.Below:
            new_node = self.get_valid_child(self.current_node)
            # WORDSNET-27816 here we jump over an empty Body.
            if self.current_node.node_type == NodeType.Body and new_node is None:
                self.current_position.move_node_end()
            elif new_node is not self.current_node:
                self.current_position = DocumentPosition.create_position_before(new_node)

        self.on_moved(movement)

    def on_moved(self, movement: DocumentPositionMovement) -> None:
        # Implementation is not required.
        pass

    @property
    def range(self) -> NodeRange:
        return self.__range

    def reset(self) -> None:
        self.current_position = None

    def __iter__(self):
        return self

    def __next__(self):
        if self.move_next():
            return self.current
        raise StopIteration

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
