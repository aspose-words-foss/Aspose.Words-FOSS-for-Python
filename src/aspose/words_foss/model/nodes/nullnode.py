from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class NullNode(Node):
    def __init__(self, doc: 'DocumentBase') -> None:
        super().__init__()
        # The parent of the NullNode is the document directly.
        self.set_parent(doc)

    def accept(self, visitor: DocumentVisitor) -> bool:
        return True

    def get_text(self) -> str:
        return ""

    @property
    def node_type(self) -> NodeType:
        return NodeType.Null