from __future__ import annotations
import datetime

from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')


class MoveToRangeStart(MoveRangeStart):
    def __init__(self, doc: DocumentBase, id: int, author: str, name: str, dateTime: datetime.datetime, displacedBy: DisplacedByType) -> None:
        super().__init__(doc, id, author, name, dateTime, displacedBy)

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_move_to_range_start(self))

    @property
    def node_type(self) -> NodeType:
        return NodeType.MoveToRangeStart