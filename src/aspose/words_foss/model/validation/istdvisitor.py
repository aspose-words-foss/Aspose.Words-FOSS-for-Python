from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.text.specialchar import SpecialChar
else:
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnote import Footnote


class IstdVisitor(DocumentVisitor):
    def on_doc_pr(self, docPr: DocPr) -> None:
        raise NotImplementedError

    def on_para_pr(self, paraPr: ParaPr) -> None:
        raise NotImplementedError

    def on_row_pr(self, cellPr: TablePr) -> None:
        raise NotImplementedError

    def on_run_pr(self, runPr: RunPr) -> None:
        raise NotImplementedError

    def run(self, doc: DocumentBase) -> None:
        self.on_run_pr(doc.styles.default_run_pr)
        self.on_para_pr(doc.styles.default_para_pr)

        doc.accept(self)

        self.visit_footnote_separators(doc)
        self.on_doc_pr(doc.doc_pr)

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        self.on_run_pr(fieldEnd.run_pr)
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        self.on_run_pr(fieldSeparator.run_pr)
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: "FieldStart") -> VisitorAction:
        self.on_run_pr(fieldStart.run_pr)
        return VisitorAction.Continue

    def visit_footnote_separators(self, doc: DocumentBase) -> None:
        for separator in doc.footnote_separators:
            separator.accept(self)

    def visit_footnote_start(self, footnote: "Footnote") -> VisitorAction:
        self.on_run_pr(footnote.run_pr)
        return VisitorAction.Continue

    def visit_form_field(self, formField: FormField) -> VisitorAction:
        self.on_run_pr(formField.run_pr)
        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        self.on_para_pr(paragraph.para_pr)
        self.on_run_pr(paragraph.paragraph_break_run_pr)

        if paragraph.para_pr.has_format_revision:
            self.on_para_pr(paragraph.para_pr.format_revision.rev_pr)

        if paragraph.paragraph_break_run_pr.has_format_revision:
            self.on_run_pr(paragraph.paragraph_break_run_pr.format_revision.rev_pr)

        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        self.on_row_pr(row.table_pr)
        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        self.on_run_pr(run.run_pr)

        if run.run_pr.has_format_revision:
            self.on_run_pr(run.run_pr.format_revision.rev_pr)

        return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        self.on_run_pr(shape.run_pr)
        return VisitorAction.Continue

    def visit_special_char(self, specialChar: SpecialChar) -> VisitorAction:
        # WORDSNET-15076 Collect styles from special character nodes to avoid loss of styles.
        self.on_run_pr(specialChar.run_pr)
        return VisitorAction.Continue

    def visit_structured_document_tag_start(self, sdt: StructuredDocumentTag) -> VisitorAction:
        self.on_run_pr(sdt.contents_run_pr)
        self.on_run_pr(sdt.end_character_run_pr)
        return VisitorAction.Continue