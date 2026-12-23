from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocMergerVisitor(DocumentVisitor):
    def __init__(self, stopSection: 'Section') -> None:
        super().__init__()
        self.__stop_section: 'Section' = stopSection
        self.__has_footnotes: bool = False
        self.__has_form_fields: bool = False

    @property
    def has_footnotes(self) -> bool:
        return self.__has_footnotes

    @has_footnotes.setter
    def has_footnotes(self, value: bool) -> None:
        self.__has_footnotes = value

    @property
    def has_form_fields(self) -> bool:
        return self.__has_form_fields

    @has_form_fields.setter
    def has_form_fields(self, value: bool) -> None:
        self.__has_form_fields = value

    def visit_footnote_start(self, footnote: 'Footnote') -> VisitorAction:
        if footnote.footnote_type == FootnoteType.Footnote:
            self.has_footnotes = True
        return super().visit_footnote_start(footnote)

    def visit_form_field(self, formField: 'FormField') -> VisitorAction:
        self.has_form_fields = True
        return super().visit_form_field(formField)

    def visit_section_end(self, section: 'Section') -> VisitorAction:
        if section is self.__stop_section:
            return VisitorAction.Stop
        return super().visit_section_end(section)