from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.story import Story
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document import wordutil
else:
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')


class Body(Story):
    def __init__(self, doc: DocumentBase) -> None:
        super().__init__(doc, StoryType.MainText)

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_body_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_body_start(self)

    def can_insert(self, newChild: Node) -> bool:
        if (newChild.node_type == NodeType.StructuredDocumentTagRangeStart or
                newChild.node_type == NodeType.StructuredDocumentTagRangeEnd):
            return True

        return super().can_insert(newChild)

    def ensure_minimum(self) -> None:
        # WORDSNET-897 A table cannot be a last element in a body.
        wordutil.ensure_non_empty_story(self)

    @property
    def node_type(self) -> NodeType:
        return NodeType.Body

    @property
    def parent_section(self) -> 'Section':
        # C# casts ParentNode to Section.
        return self.parent_node