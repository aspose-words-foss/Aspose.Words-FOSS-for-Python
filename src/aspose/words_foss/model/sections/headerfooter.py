from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.document.wordutil import header_footer_type_to_story_type
    from aspose.words_foss.model.document.wordutil import story_type_to_header_footer_type
else:
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    header_footer_type_to_story_type = _lazy_import(globals(), 'header_footer_type_to_story_type', 'aspose.words_foss.model.document.wordutil', 'header_footer_type_to_story_type')
    story_type_to_header_footer_type = _lazy_import(globals(), 'story_type_to_header_footer_type', 'aspose.words_foss.model.document.wordutil', 'story_type_to_header_footer_type')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class HeaderFooter(Story):
    def __init__(self, doc: DocumentBase, headerFooterType: HeaderFooterType) -> None:
        super().__init__(doc, header_footer_type_to_story_type(headerFooterType))

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_header_footer_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_header_footer_start(self)

    @property
    def header_footer_type(self) -> HeaderFooterType:
        return story_type_to_header_footer_type(self.story_type)

    @property
    def is_header(self) -> bool:
        return (
            self.header_footer_type == HeaderFooterType.HeaderPrimary
            or self.header_footer_type == HeaderFooterType.HeaderFirst
            or self.header_footer_type == HeaderFooterType.HeaderEven
        )

    @property
    def is_linked_to_previous(self) -> bool:
        # Header footer is linked to previous when it has no child nodes (or when it does not exist).
        return not self.has_child_nodes

    @is_linked_to_previous.setter
    def is_linked_to_previous(self, value: bool) -> None:
        if value:
            # If want to link to previous, just clear this header footer.
            self.remove_all_children()
        else:
            # If want to unlink from previous, need to have at least one paragraph.
            if not self.has_child_nodes:
                self.append_child(Paragraph(self.document))

    @property
    def node_type(self) -> NodeType:
        return NodeType.HeaderFooter

    @property
    def parent_section(self) -> 'Section':
        return self.parent_node


from inspect import getattr_static as _static

HeaderFooter.__init__ = _api.keywords(_static(HeaderFooter, '__init__'), False, [['doc', 'headerFooterType']])
