from __future__ import annotations
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class EmptyCompositeNode(CompositeNode):
    def accept(self, visitor: DocumentVisitor) -> bool:
        return True

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return VisitorAction.SkipThisNode

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return VisitorAction.SkipThisNode

    def can_insert(self, node: Node) -> bool:
        return False

    @property
    def node_type(self) -> NodeType:
        return NodeType.System