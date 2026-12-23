from __future__ import annotations

from enum import IntEnum

from aspose.foundation.base import enumutilpal
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class ListItemProcessor(DocumentVisitor):

    class ListNumberingArea(IntEnum):
        Body = 0
        HeaderFooter = 1
        Footnote = 2
        Endnote = 3
        Shape = 4
        Comment = 5

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    _number_of_areas: int = enumutilpal.get_effective_array_length(ListNumberingArea, 6)

    def on_numbering_area_end(self) -> None:
        raise NotImplementedError

    def on_numbering_area_start(self, area: ListItemProcessor.ListNumberingArea) -> None:
        raise NotImplementedError

    def visit_body_end(self, body: Body) -> VisitorAction:
        self.on_numbering_area_end()
        return VisitorAction.Continue

    def visit_body_start(self, body: Body) -> VisitorAction:
        self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.Body)
        return VisitorAction.Continue

    def visit_comment_end(self, comment: Comment) -> VisitorAction:
        self.on_numbering_area_end()
        return VisitorAction.Continue

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.Comment)
        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: Footnote) -> VisitorAction:
        self.on_numbering_area_end()
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        footnote_type = footnote.footnote_type
        if footnote_type == FootnoteType.Footnote:
            self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.Footnote)
        elif footnote_type == FootnoteType.Endnote:
            self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.Endnote)
        else:
            raise ArgumentOutOfRangeException()
        return VisitorAction.Continue

    def visit_header_footer_end(self, headerFooter: HeaderFooter) -> VisitorAction:
        self.on_numbering_area_end()
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.HeaderFooter)
        return VisitorAction.Continue

    def visit_shape_end(self, shape: Shape) -> VisitorAction:
        self.on_numbering_area_end()
        return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        self.on_numbering_area_start(ListItemProcessor.ListNumberingArea.Shape)
        return VisitorAction.Continue
