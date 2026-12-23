from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.styles.tablestyle import TableStyle


class RunPrCollectorBase(DocumentVisitor):

    def collect_from_document(self, doc: DocumentBase) -> None:
        self.collect_from_styles(doc.styles)
        self.collect_from_lists(doc.lists)

    def collect_from_lists(self, lists: ListCollection) -> None:
        for i in range(lists.list_def_count):
            list_def = lists.get_list_def_by_index(i)
            for level in list_def.levels:
                self.do_handle_run_pr(level.run_pr)

        for list_ in lists:
            for level_override in list_.overrides:
                if level_override.IsFormatting:
                    self.do_handle_run_pr(level_override.list_level.run_pr)

    def collect_from_styles(self, styles: StyleCollection) -> None:
        self.do_handle_run_pr(styles.default_run_pr)

        for style in styles:
            self.do_handle_run_pr(style.run_pr)

            if style.type_ == StyleType.Table:
                self.collect_from_table_style(style)
            # Do nothing otherwise. Already collected all runprs.

    def collect_from_table_style(self, style: TableStyle) -> None:
        for conditional_style in style.conditional_styles.defined_styles:
            self.do_handle_run_pr(conditional_style.run_pr)

    def do_handle_run_pr(self, runPr: RunPr) -> None:
        raise NotImplementedError

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        self.do_handle_run_pr(comment.run_pr)
        return VisitorAction.Continue

    def visit_document_end(self, doc: Document) -> VisitorAction:
        self.collect_from_document(doc)
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        self.do_handle_run_pr(fieldEnd.run_pr)
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        self.do_handle_run_pr(fieldSeparator.run_pr)
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        self.do_handle_run_pr(fieldStart.run_pr)
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        self.do_handle_run_pr(footnote.run_pr)
        return VisitorAction.Continue

    def visit_form_field(self, formField: FormField) -> VisitorAction:
        self.do_handle_run_pr(formField.run_pr)
        return VisitorAction.Continue

    def visit_glossary_document_end(self, glossary: GlossaryDocument) -> VisitorAction:
        self.collect_from_document(glossary)
        return VisitorAction.Continue

    def visit_group_shape_start(self, groupShape: GroupShape) -> VisitorAction:
        self.do_handle_run_pr(groupShape.run_pr)
        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        self.do_handle_run_pr(paragraph.paragraph_break_run_pr)
        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        self.do_handle_run_pr(run.run_pr)
        return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        self.do_handle_run_pr(shape.run_pr)
        return VisitorAction.Continue

    def visit_special_char(self, specialChar: SpecialChar) -> VisitorAction:
        self.do_handle_run_pr(specialChar.run_pr)
        return VisitorAction.Continue