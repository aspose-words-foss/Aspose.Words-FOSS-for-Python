from __future__ import annotations

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class TxtWriter_partial_part_1:
    def visit_cell_end(self, cell: Cell) -> VisitorAction:
        if self.save_options.preserve_table_layout:
            self.table_builder.end_cell()
        return VisitorAction.Continue

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        if self.save_options.preserve_table_layout:
            # WORDSNET-6949 Disable processing of the "previous" cells content.
            if not self.table_builder.start_cell(cell):
                return VisitorAction.SkipThisNode
        elif cell.cell_pr.is_merged_to_previous:
            # WORDSNET-7020 Skip the merged cells to avoid data duplication in an output.
            return VisitorAction.SkipThisNode
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        # If the field has separator, the output was already unlocked.
        if not fieldEnd.has_separator and self.is_locked:  # WORDSNET-11447
            self.unlock()
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        if self.is_locked:  # WORDSNET-11447
            self.unlock()
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        if fieldStart.field_type == FieldType.FieldMacroButton:
            self.append_text(fieldStart.get_field().display_text)
        self.lock()
        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: OfficeMath) -> VisitorAction:
        # FOSS
        return VisitorAction.SkipThisNode

    def visit_paragraph_end(self, paragraph: Paragraph) -> VisitorAction:
        if not self.is_locked:
            list_label = self._TxtWriter__cached_list_labels_stack[-1]

            if list_label is not None:
                self.append_text(self.build_list_label(list_label))

            # WORDSNET-8796 MS Word writes the end of table cell as CR only (not CR+LF).
            self.append_text(
                controlchar.Cr
                if paragraph.is_end_of_cell and not self.save_options.preserve_table_layout
                else self.save_options.paragraph_break)

        self._TxtWriter__cached_list_labels_stack.pop()
        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: Paragraph) -> VisitorAction:
        self._TxtWriter__block_quote_level = paragraph.html_block_quote_level

        # The list label is written to the stack to handle nested paragraphs.
        # None means there is no label to write, or it has already been written.
        self._TxtWriter__cached_list_labels_stack.append(
            paragraph.list_label if paragraph.has_list_label else None)

        # WORDSNET-19050 Start accumulating text for the paragraph inside a table.
        if self.save_options.preserve_table_layout and self.is_in_table:
            self.table_builder.start_paragraph(paragraph)

        return VisitorAction.Continue

    def visit_row_end(self, row: Row) -> VisitorAction:
        if self.save_options.preserve_table_layout:
            self.table_builder.end_row()
        return VisitorAction.Continue

    def visit_row_start(self, row: Row) -> VisitorAction:
        if self.save_options.preserve_table_layout:
            self.table_builder.start_row()
        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        if not self.is_locked:
            from aspose.words_foss.rw.txt.writer.txtwriter import TxtWriter

            list_label = self._TxtWriter__cached_list_labels_stack[-1]

            text = TxtWriter.get_text(run)

            if list_label is not None:
                # This loop ends with i at the first character that is neither a page
                # break nor a column break. Those breaks are single BMP characters, so
                # this index is the same in code points and in UTF-16 units.
                i = 0
                while i < len(text):
                    ch = text[i]
                    if ch != controlchar.PageBreakChar and ch != controlchar.ColumnBreakChar:
                        break
                    i += 1

                # If run.Text starts with breaks, write them before the list label.
                if i > 0:
                    self.append_text(text[:i])

                # If there are non-breaking characters in the run, write the label and then them.
                if i < len(text):
                    self.append_text(self.build_list_label(list_label))
                    # Add a space after the label; it looks best in plain text.
                    self.append_text(" ")
                    text = text[i:]

                    # The label is written for this paragraph now, so mark it as written.
                    self._TxtWriter__cached_list_labels_stack.pop()
                    self._TxtWriter__cached_list_labels_stack.append(None)

            # WORDSNET-8213 / WORDSNET-16814 / WORDSNET-17853 BiDi marks around the run.
            if self.save_options.add_bidi_marks:
                self.append_text_bi_di_aware(text, run)
            else:
                self.append_text(text)

        return VisitorAction.Continue