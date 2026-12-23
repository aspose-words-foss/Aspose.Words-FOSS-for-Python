from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class StructuredDocumentTagRangeEnd(Node):
    def __init__(self, doc: 'DocumentBase', id: int) -> None:
        super().__init__(doc)
        self.id = id

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_structured_document_tag_range_end(self))

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.StructuredDocumentTagRangeEnd

    def set_id_internal(self, id: int) -> None:
        self.id = id