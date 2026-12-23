from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')


class RangeEnumerator(NodeEnumerator):

    def __init__(self, range: NodeRange) -> None:
        super().__init__(range, False)

    def find_valid_node_above(self) -> Node:
        return self.get_valid_parent(self.current_node)

    def find_valid_node_below(self) -> Node:
        if self.current_node.node_type == NodeType.Body:
            return self.current_node

        if self.current_node.node_type == NodeType.HeaderFooter:
            return self.current_node.parent_node.body

        return self.get_valid_child(self.current_node)

    def is_ending_ranged_sdt(self) -> bool:
        return self.range.is_end_included and (
            self.range.end.node.node_type == NodeType.StructuredDocumentTagRangeStart
        )

    def is_ranged_sdt_end_achieved(self) -> bool:
        if (not self.is_ending_ranged_sdt()
                or self.current_node.node_type != NodeType.StructuredDocumentTagRangeEnd):
            return False

        sdt_start = self.range.end.node
        sdt_end = self.current_node

        return sdt_start.range_end is sdt_end

    def is_ranged_sdt_start_achieved(self) -> bool:
        return (self.is_ending_ranged_sdt()
                and self.is_end_node
                and (self.current_node.node_type == NodeType.StructuredDocumentTagRangeStart))

    def notify_moved(self, movement: DocumentPositionMovement) -> None:
        if movement == DocumentPositionMovement.Above:
            new_node = self.find_valid_node_above()
            if new_node is not self.current_node:
                self.current_position = DocumentPosition.create_position_after(new_node)

        elif movement == DocumentPositionMovement.Below:
            new_node = self.find_valid_node_below()
            if new_node is not self.current_node:
                self.current_position = DocumentPosition.create_position_before(new_node)

        elif movement == DocumentPositionMovement.StartEnd:
            if self.is_ranged_sdt_start_achieved():
                self.current_position.move(None, True, True, True, False, True, self)
            elif self.is_ranged_sdt_end_achieved():
                self.current_position = DocumentPosition.create_position_after(self.range.end.node)