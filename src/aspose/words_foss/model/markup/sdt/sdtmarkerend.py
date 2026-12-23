from __future__ import annotations
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel


class SdtMarkerEnd(Node):
    def __init__(self, doc: DocumentBase, id: int, level: MarkupLevel) -> None:
        super().__init__(doc)
        self.Id = id
        self.Level = level

    def accept(self, visitor: DocumentVisitor) -> bool:
        return True

    @property
    def node_type(self) -> NodeType:
        return NodeType.System