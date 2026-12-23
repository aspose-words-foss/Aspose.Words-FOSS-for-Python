from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.navigation.nodeextractbehavior import NodeExtractBehavior
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')


class NodeRangeVisitingHelper(NodeEnumerator):
    def __init__(self, range: NodeRange, visitor: DocumentVisitor, modifier: INodeModifier, extractBehavior: NodeExtractBehavior) -> None:
        super().__init__(range)
        self.__visitor = visitor
        self.__modifier = modifier
        self.__extract_behavior = extractBehavior

    def on_moved(self, movement: DocumentPositionMovement) -> None:
        if movement == DocumentPositionMovement.Above:
            self.current_node.accept_end(self.__visitor)

    def send_visitor_to_node_range(self) -> None:
        while self.move_to_next_node():
            if not self.current_node.is_composite:
                # Clone the node if needed. This might be the case when the node is modified by the modifier
                # or when the node is the start or end node of the run that is being cut.
                current_node = self.extract_current_node(self.__modifier, self.__extract_behavior)
                if current_node is not None:
                    current_node.accept(self.__visitor)
            else:
                self.current_node.accept_start(self.__visitor)