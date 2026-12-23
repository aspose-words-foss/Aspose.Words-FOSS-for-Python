from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.saving.markdownlistexportmode import MarkdownListExportMode
    from aspose.words_foss.model.saving.markdownofficemathexportmode import MarkdownOfficeMathExportMode
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.rw.txt.writer.txtwriterbase import TxtWriterBase
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    MarkdownListExportMode = _lazy_import(globals(), 'MarkdownListExportMode', 'aspose.words_foss.model.saving.markdownlistexportmode', 'MarkdownListExportMode')
    MarkdownOfficeMathExportMode = _lazy_import(globals(), 'MarkdownOfficeMathExportMode', 'aspose.words_foss.model.saving.markdownofficemathexportmode', 'MarkdownOfficeMathExportMode')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    TxtWriterBase = _lazy_import(globals(), 'TxtWriterBase', 'aspose.words_foss.rw.txt.writer.txtwriterbase', 'TxtWriterBase')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.rw.markdown.writer.markdownfieldwriter import MarkdownFieldWriter
    from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter
    from aspose.words_foss.rw.markdown.writer.markdowntablewriter import MarkdownTableWriter
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.sections.section import Section
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.tables.table import Table


class MarkdownWriter_partial_part_1:
    """Part 1 of MarkdownWriter: a mixin that MarkdownWriter inherits."""

    def append_text(self, text: str, isNeedEscaping: bool = True) -> None:
        self.paragraph_writer.append_text(text, isNeedEscaping)

    @property
    def field_writer(self) -> 'MarkdownFieldWriter':
        return self._MarkdownWriter__field_writers[-1] if self.is_in_field else None

    @field_writer.setter
    def field_writer(self, value: 'MarkdownFieldWriter') -> None:
        self._MarkdownWriter__field_writers.append(value)

    def flush_bookmarks(self) -> None:
        for bookmark_name in self._MarkdownWriter__bookmarks:
            # Most Markdown editors don't currently process the markup inside
            # wide-range anchor html tag. Therefore, BookmarkEnd (</a>) comes right after BookmarkStart (<a name="bmk">).
            html_anchor = f'<a name="{bookmark_name}"></a>'
            self.append_text(html_anchor, False)

        # Since we're writing BookmarkEnd right after BookmarkStart, there's no need to resolve
        # bookmark nesting. We just write the entire list and clear it.
        self._MarkdownWriter__bookmarks.clear()

    def get_list_label(self, paragraph: 'Paragraph') -> str:
        if not paragraph.is_list_item:
            return None

        self.update_list_labels()

        return paragraph.list_label.label_string

    def get_list_label_as_run(self, paragraph: 'Paragraph') -> Run:
        label = self.get_list_label(paragraph)
        if not label:
            return None

        # Let's add by default space character at the end of the list label, if it is not there yet.
        # This improves visual looking and also avoids possible collisions when list item is emphasized.
        if not stringutil.is_white_space(ord(label[len(label) - 1])):
            label = f"{label} "

        run_pr = paragraph.list_label.get_expanded_run_pr(True, RunPrExpandFlags.DocumentDefaults)
        return Run(self.document, label, run_pr)

    def get_paragraph_writer_by_node(self, paragraph: 'Paragraph') -> 'MarkdownParagraphWriter':
        if len(self._MarkdownWriter__paragraph_writers) > 0:
            return self._MarkdownWriter__paragraph_writers[-1].get_paragraph_writer_by_node(paragraph)

        if self.prev_paragraph_writer is not None:
            return self.prev_paragraph_writer.get_paragraph_writer_by_node(paragraph)

        return None

    def has_non_empty_list_label(self, paragraph: 'Paragraph') -> bool:
        return bool(self.get_list_label(paragraph))

    @property
    def is_in_field(self) -> bool:
        return len(self._MarkdownWriter__field_writers) > 0

    @property
    def is_in_table(self) -> bool:
        return len(self._MarkdownWriter__table_writers) > 0

    @property
    def paragraph_writer(self) -> 'MarkdownParagraphWriter':
        return stackextension.top(self._MarkdownWriter__paragraph_writers)

    @paragraph_writer.setter
    def paragraph_writer(self, value: 'MarkdownParagraphWriter') -> None:
        self.prev_paragraph_writer = self.paragraph_writer
        if value is None:
            if len(self._MarkdownWriter__paragraph_writers) > 0:
                self._MarkdownWriter__paragraph_writers.pop()
        else:
            self._MarkdownWriter__paragraph_writers.append(value)

    @property
    def table_writer(self) -> 'MarkdownTableWriter':
        return self._MarkdownWriter__table_writers[-1] if self.is_in_table else None

    @table_writer.setter
    def table_writer(self, value: 'MarkdownTableWriter') -> None:
        self._MarkdownWriter__table_writers.append(value)

    def update_list_labels(self) -> None:
        if self._MarkdownWriter__is_list_labels_updated:
            return

        self.document.update_list_labels()
        self._MarkdownWriter__is_list_labels_updated = True

    def visit_bookmark_start(self, bookmarkStart: 'BookmarkStart') -> VisitorAction:
        if bookmarkStart.name != "_GoBack":
            # ToLowerInvariant() is a workaround for html import of mixed case links.
            # See TestExportMixedCaseLinks() for more details.
            self._MarkdownWriter__bookmarks.append(bookmarkStart.name.lower())

        return VisitorAction.Continue

    def visit_cell_end(self, cell: 'Cell') -> VisitorAction:
        self.table_writer.on_cell_end(cell)
        return VisitorAction.Continue

    def visit_cell_start(self, cell: 'Cell') -> VisitorAction:
        self.table_writer.on_cell_start(cell)
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: 'FieldEnd') -> VisitorAction:
        text = self.field_writer.on_field_end(fieldEnd)
        self._MarkdownWriter__field_writers.pop()

        # If the field is nested, then append its text to a parent Field.
        if self.is_in_field:
            self.field_writer.append_to_field_result(text)
        else:
            self.append_text(text, False)

        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: 'FieldSeparator') -> VisitorAction:
        self.field_writer.on_field_separator(fieldSeparator)
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: 'FieldStart') -> VisitorAction:
        from aspose.words_foss.rw.markdown.writer.markdownfieldwriter import MarkdownFieldWriter

        self.field_writer = MarkdownFieldWriter.create(fieldStart, self.link_definition_writer, self)
        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: 'Footnote') -> VisitorAction:
        self.footnote_writer.on_footnote_end()
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: 'Footnote') -> VisitorAction:
        self.footnote_writer.on_footnote_start(footnote)

        # Append emphases to the parent paragraph of the footnote.
        self.paragraph_writer.append_emphases(footnote)

        # Append footnote reference mark.
        self.paragraph_writer.append_text(self.footnote_writer.reference, False)

        return VisitorAction.Continue

    def visit_group_shape_start(self, group: 'GroupShape') -> VisitorAction:
        if self.image_writer.on_shape(group):
            self.append_text(self.image_writer.text)

        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: 'OfficeMath') -> VisitorAction:
        mode = self.save_options.office_math_export_mode

        # FOSS MathML export routed OfficeMath through the removed HTML writer; degrade
        # gracefully by skipping (emit nothing), consistent with the Latex/MarkItDown modes.
        # WORDSNET-28492 Added export OfficeMath to Latex.
        # WORDSNET-28766 Added export OfficeMath to MarkItDown-compatible Latex.
        if mode in (
            MarkdownOfficeMathExportMode.MathML,
            MarkdownOfficeMathExportMode.Latex,
            MarkdownOfficeMathExportMode.MarkItDown,
        ):
            # FOSS
            return VisitorAction.SkipThisNode

        return VisitorAction.Continue

    def visit_paragraph_end(self, paragraph: 'Paragraph') -> VisitorAction:
        # Flush all opened fields.
        for field_writer in reversed(self._MarkdownWriter__field_writers):
            self.paragraph_writer.append_text(field_writer.flush_text(), False)

        # Write closing emphases for a very last run.
        self.paragraph_writer.on_run(None)

        # WORDSNET-24544 Remove dummy run we created in VisitParagraphStart().
        if (self.save_options.list_export_mode == MarkdownListExportMode.PlainText) and self.has_non_empty_list_label(paragraph):
            paragraph.remove_child(paragraph.first_run)

        if self.is_in_table:
            self.table_writer.add_paragraph(self.paragraph_writer)
        elif self.is_in_footnote:
            self.footnote_writer.add_paragraph(self.paragraph_writer)
        else:
            self.paragraph_writer.write()

        if self.paragraph_writer.html_syntax_required:
            self._MarkdownWriter__html_syntax_consumers -= 1

        self.paragraph_writer = None
        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: 'Paragraph') -> VisitorAction:
        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        self.paragraph_writer = MarkdownParagraphWriter(paragraph, self)

        if self.paragraph_writer.html_syntax_required:
            self._MarkdownWriter__html_syntax_consumers += 1

        # WORDSNET-24544 A new option is introduced. When it is enabled, we should write
        # list labels as raw text.
        if self.save_options.list_export_mode == MarkdownListExportMode.PlainText:
            # To process possible emphasizes in list item, lets add dummy run and process it in a usual way.
            # Then we remove it in VisitParagraphEnd().
            list_label_run = self.get_list_label_as_run(paragraph)
            if list_label_run is not None:
                paragraph.prepend_child(list_label_run)

        return VisitorAction.Continue

    def visit_row_end(self, row: 'Row') -> VisitorAction:
        self.table_writer.on_row_end(row)
        return VisitorAction.Continue

    def visit_row_start(self, row: 'Row') -> VisitorAction:
        self.table_writer.on_row_start(row)
        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter

        # WORDSNET-24585 Don't write hidden runs.
        if inlinehelper.fetch_attr(run, fontattr.Hidden) == AttrBoolEx.True_:
            return VisitorAction.Continue

        # WORDSNET-25772 Don't write runs that are child for TextBox.
        if MarkdownWriter.is_in_text_box(run):
            return VisitorAction.Continue

        # Writes all the open bookmarks before the upcoming Run.
        self.flush_bookmarks()

        if self.is_in_field:
            self.field_writer.on_run(run)
        else:
            self.paragraph_writer.on_run(run)

        return VisitorAction.Continue

    def visit_shape_start(self, shape: 'Shape') -> VisitorAction:
        from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter

        if (shape.horizontal_rule is not None) and shape.horizontal_rule.on:
            self.append_text(MarkdownWriter._MarkdownWriter__horizontal_rule)
        elif self.image_writer.on_shape(shape):
            # WORDSNET-24969 We don't need to escape characters (* and _) for ImageWriter, as there is either file name, or base64 image data.
            self.append_text(self.image_writer.text, False)

        return VisitorAction.Continue

    def visit_table_end(self, table: 'Table') -> VisitorAction:
        self.table_writer.on_table_end()

        if self.table_writer.html_syntax_required:
            self._MarkdownWriter__html_syntax_consumers -= 1

        self._MarkdownWriter__table_writers.pop()

        if self.is_in_table:
            self.table_writer.on_nested_table_end()

        return VisitorAction.Continue

    def visit_table_start(self, table: 'Table') -> VisitorAction:
        from aspose.words_foss.rw.markdown.writer.markdowntablewriter import MarkdownTableWriter

        if self.is_in_table:
            self.table_writer = self.table_writer.start_nested_table(table)
        else:
            self.table_writer = MarkdownTableWriter(table, self)
            if self.table_writer.html_syntax_required:
                self._MarkdownWriter__html_syntax_consumers += 1

            self.table_writer.on_table_start()

        return VisitorAction.Continue

    def write_all_headers_footers(self, section: 'Section') -> None:
        # In markdown we need to separate a content of the HeadersFooters from a content of the Bodies
        # using a blank line to avoid undesirable lazy paragraph continuation.
        if section.is_first_section:
            self.headers_footers_builder.append(self.save_options.paragraph_break)

        TxtWriterBase.write_all_headers_footers(self, section)