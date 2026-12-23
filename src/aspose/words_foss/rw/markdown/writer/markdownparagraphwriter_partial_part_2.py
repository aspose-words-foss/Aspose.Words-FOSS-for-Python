from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.saving.markdownemptyparagraphexportmode import MarkdownEmptyParagraphExportMode
    from aspose.words_foss.model.saving.markdownlinebreakexportmode import MarkdownLineBreakExportMode
    from aspose.words_foss.model.saving.markdownlistexportmode import MarkdownListExportMode
    from aspose.words_foss.rw.txt.writer.txtwriterbase import TxtWriterBase
else:
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    MarkdownEmptyParagraphExportMode = _lazy_import(globals(), 'MarkdownEmptyParagraphExportMode', 'aspose.words_foss.model.saving.markdownemptyparagraphexportmode', 'MarkdownEmptyParagraphExportMode')
    MarkdownLineBreakExportMode = _lazy_import(globals(), 'MarkdownLineBreakExportMode', 'aspose.words_foss.model.saving.markdownlinebreakexportmode', 'MarkdownLineBreakExportMode')
    MarkdownListExportMode = _lazy_import(globals(), 'MarkdownListExportMode', 'aspose.words_foss.model.saving.markdownlistexportmode', 'MarkdownListExportMode')
    TxtWriterBase = _lazy_import(globals(), 'TxtWriterBase', 'aspose.words_foss.rw.txt.writer.txtwriterbase', 'TxtWriterBase')


def _utf16_length(text: str) -> int:
    return sum(2 if ord(c) > 0xFFFF else 1 for c in text)


class MarkdownParagraphWriter_partial_part_2:

    def append_atx_heading(self) -> None:
        self._MarkdownParagraphWriter__styles_markers.append('#', self.atx_heading_level)
        self._MarkdownParagraphWriter__styles_markers.append(' ')

    def append_direct_list_label(self) -> None:
        # Append direct list label.
        self._MarkdownParagraphWriter__direct_list_label_position = self._MarkdownParagraphWriter__styles_markers.length
        self._MarkdownParagraphWriter__styles_markers.append(self.direct_list_label)

        # Update first list style label position.
        if self._MarkdownParagraphWriter__first_list_style_label_position == -1:
            self._MarkdownParagraphWriter__first_list_style_label_position = self._MarkdownParagraphWriter__direct_list_label_position

    def append_emphases(self, inline: IInline) -> None:
        # Ignore emphases inside code blocks.
        if not self.is_indented_code and not self.is_fenced_code:
            self._MarkdownParagraphWriter__emphases_writer.append_emphases(inline)

    def append_indented_code(self) -> None:
        self._MarkdownParagraphWriter__styles_markers.append(' ', Block.MaxIndentationLength + 1)

    def append_leaf_blocks(self) -> None:
        if self.is_indented_code:
            self.append_indented_code()
        elif self.is_heading:
            if self.is_in_cell:
                # WORDSNET-20407 Headings are not allowed inside cells in markdown.
                # Write them as corresponding <h1>-<h6> HTML tags.
                self.write_html_heading(True)
            else:
                # An ATXHeading cannot be multiline, so it should be converted to a SetextHeading in this case.
                if self.is_multiline:
                    self._MarkdownParagraphWriter__is_setext_heading = True

                if not self._MarkdownParagraphWriter__is_setext_heading:
                    self.append_atx_heading()

    @property
    def first_content_line_index(self) -> int:
        content_lines = self._MarkdownParagraphWriter__content_lines
        if content_lines.count <= 1:
            return content_lines.count - 1

        # Do not consider very first blank line, because it is not a content line, but paragraph separator.
        return 1 if stringutil.contains_only_whitespaces(content_lines[0]) else 0

    @property
    def first_list_style_label_position(self) -> int:
        return self._MarkdownParagraphWriter__first_list_style_label_position

    def insert_missed_list_levels(self, position: int) -> None:
        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter


        missed_list_levels_count = self.get_missed_list_levels_count()
        if missed_list_levels_count < 1:
            return

        self._MarkdownParagraphWriter__first_list_style_label_position = position

        for i in range(missed_list_levels_count):
            # Missed list levels should be filled with blank list marker.

            # Whitespace characters in cell will be stripped, so use HTML tag.
            if self.is_in_cell:
                missed_level_filler = MarkdownParagraphWriter._MarkdownParagraphWriter__html_indent
            else:
                missed_level_filler = self.list_labels[i]

            self._MarkdownParagraphWriter__styles_markers.insert(
                self._MarkdownParagraphWriter__first_list_style_label_position, missed_level_filler)

            # Update direct list marker position.
            self._MarkdownParagraphWriter__direct_list_label_position += _utf16_length(missed_level_filler)

    @property
    def is_first_empty_paragraph(self) -> bool:
        paragraph = self._MarkdownParagraphWriter__paragraph
        if not paragraph.is_empty_or_contains_only_cross_annotation:
            return False

        prev_paragraph = paragraph.previous_sibling
        if not isinstance(prev_paragraph, Paragraph):
            return True

        return not prev_paragraph.is_empty_or_contains_only_cross_annotation

    @property
    def is_first_para_in_footnote(self) -> bool:
        if self.is_in_footnote:
            prev_paragraph_writer = self._MarkdownParagraphWriter__prev_paragraph_writer
            return (prev_paragraph_writer is None) or (
                self._MarkdownParagraphWriter__parent_footnote is not prev_paragraph_writer._MarkdownParagraphWriter__parent_footnote)

        return False

    @property
    def is_last_empty_paragraph(self) -> bool:
        paragraph = self._MarkdownParagraphWriter__paragraph
        if not paragraph.is_empty_or_contains_only_cross_annotation:
            return False

        next_paragraph = paragraph.next_sibling
        if not isinstance(next_paragraph, Paragraph):
            return True

        return not next_paragraph.is_empty_or_contains_only_cross_annotation

    @property
    def is_multiline(self) -> bool:
        content_lines = self._MarkdownParagraphWriter__content_lines

        # Do not consider very first blank line, because it is not a content line, but paragraph separator.
        return ((content_lines.count > 2) or
                ((content_lines.count == 2) and not stringutil.contains_only_whitespaces(content_lines[0])))

    def is_need_lazy_continuation(self, contentLine: StringBuilder, lineIndex: int) -> bool:
        # We need to indent all lines except of the very first line in footnote.
        if self.is_in_footnote and ((lineIndex != 0) or not self.is_first_para_in_footnote):
            return True

        if lineIndex <= self.first_content_line_index:
            return False

        if not self.is_list_item:
            return False

        if markdownutil.is_ordered_list_item(contentLine):
            # The ordered list must start from '1' to break a paragraph.
            if (contentLine[0] != '1') or not markdownutil.is_ordered_list_marker(contentLine[1]):
                return False
        elif not markdownutil.is_bullet_list_item(contentLine):
            return False

        return True

    def on_run(self, run: Run) -> None:
        self.append_emphases(run)

        if run is not None:
            text = TxtWriterBase.get_text(run)

            # Don't write custom reference mark of footnote.
            if self.is_first_para_in_footnote and run.is_first_child:
                footnote = self._MarkdownParagraphWriter__writer.footnote_writer.footnote
                if text == footnote.reference_mark:
                    return

            self.append_text(text)

    @property
    def paragraph_break(self) -> str:
        return self._MarkdownParagraphWriter__writer.save_options.paragraph_break

    @property
    def setext_heading_level(self) -> int:
        if self._MarkdownParagraphWriter__is_setext_heading:
            return min(max(self.atx_heading_level, 1), 2)
        return 0

    def update_styles_markers(self) -> None:
        # WORDSNET-24544 A new save option is introduced, consider it.
        if self.is_markdown_list_item and (
                self._MarkdownParagraphWriter__writer.save_options.list_export_mode == MarkdownListExportMode.MarkdownSyntax):
            self.update_list_labels()

            # There can be paragraph with list level greater than number of applied list styles. In this case
            # we need to append empty list markers. Also note, there cannot be missed list styles if previous
            # paragraph is not a list item.
            prev_list_item_writer = self.get_prev_list_item_writer()
            if prev_list_item_writer is not None:
                self.insert_missed_list_levels(prev_list_item_writer.first_list_style_label_position)

            # Append direct list label before very first Leaf block.
            self.append_direct_list_label()

        self.append_leaf_blocks()

    def write(self) -> None:
        # WORDSNET-28043 Added new export option for empty paragraphs.
        # Note, in CodeBlock and Footnote, we should write empty paragraphs as usual.
        if (self._MarkdownParagraphWriter__paragraph.is_empty_or_contains_only_cross_annotation
                and not self.is_in_code_block and not self.is_in_footnote):
            self.write_empty_paragraph()
            if self._MarkdownParagraphWriter__writer.save_options.empty_paragraph_export_mode == MarkdownEmptyParagraphExportMode.None_:
                return

        # Let's add one empty line for empty paragraph in order to write its styles markers properly.
        if self._MarkdownParagraphWriter__content_lines.count == 0:
            self.current_line.append("")

        self.update_styles_markers()

        if self.is_fenced_code:
            self.write_fenced_code_opening()

        self.write_content_lines()

        if self.is_fenced_code:
            self.write_fenced_code_closing()

        if self._MarkdownParagraphWriter__is_setext_heading:
            self.write_setext_heading()

        if not self.is_in_cell and not self.is_in_footnote:
            self.builder.append(self.paragraph_break)

    def write_atx_heading_closing(self) -> None:

        closing_sequence = " " + "#" * self.atx_heading_level
        if stringutil.is_ends_with(
                self._MarkdownParagraphWriter__content_lines[self.first_content_line_index], closing_sequence):
            self.builder.append(closing_sequence)

    def write_content_lines(self) -> None:
        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        html_line_break = MarkdownParagraphWriter._MarkdownParagraphWriter__html_line_break

        for i in range(self._MarkdownParagraphWriter__content_lines.count):
            content_line = self._MarkdownParagraphWriter__content_lines[i]

            self.write_styles_markers(content_line)

            # Write spaces to make lazy continuation in multiline list item or footnote.
            if self.is_need_lazy_continuation(content_line, i):
                # Lazy continuation in footnotes is blank line + indentation spaces.
                if self.is_in_footnote:
                    self.builder.append(self.paragraph_break)

                self.builder.append(' ', Block.MaxIndentationLength + 1)

            # Escape first character of the content line if it starts from a sequence that can be recognized
            # as a some non-regular paragraph block.
            if (self._MarkdownParagraphWriter__styles_markers.length == 0) and (content_line.length > 0):
                self.escape_content_line(content_line)

            # Append content line text.
            self.builder.append(content_line.replace(markdownutil.HardLineBreakSlash, self.paragraph_break))

            # Write AtxHeading closing sequence.
            if self.is_heading:
                if self.is_in_cell:
                    self.write_html_heading(False)
                elif not self._MarkdownParagraphWriter__is_setext_heading:
                    self.write_atx_heading_closing()

            # Write paragraph break for all lines except of the very last.
            if i < (self._MarkdownParagraphWriter__content_lines.count - 1):
                if self._MarkdownParagraphWriter__paragraph.is_in_cell:
                    # Line breaks are not allowed inside tables, so use html tag <br>.
                    self.builder.append(html_line_break)
                else:
                    # WORDSNET-18341 Implemented hard line breaks.
                    # We don't write line break inside code blocks and footnotes.
                    # Also, we don't write it in a very first line, if it is empty.
                    if (not self.is_in_code_block and not self.is_in_footnote
                            and ((content_line.length > 0) or (i > 0))):
                        if (self._MarkdownParagraphWriter__writer.save_options.line_break_export_mode == MarkdownLineBreakExportMode.Backslash
                                or stringutil.contains_only_whitespaces(content_line)):
                            self.builder.append("\\")
                        else:
                            self.builder.append("  ")

                    self.builder.append(self.paragraph_break)

            # The non-blank list label ('-', '+', '*' or ordinal number) must be written only for a very first line of
            # a multiline paragraph. All the rest of lines should be written with a blank list label.
            if self.has_direct_list_label and (i == self.first_content_line_index):
                for j in range(_utf16_length(self.direct_list_label) - 1):
                    self._MarkdownParagraphWriter__styles_markers[
                        self._MarkdownParagraphWriter__direct_list_label_position + j] = ' '

    def write_empty_paragraph(self) -> None:
        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        export_mode = self._MarkdownParagraphWriter__writer.save_options.empty_paragraph_export_mode

        if export_mode == MarkdownEmptyParagraphExportMode.None_:
            if self.is_last_empty_paragraph and self.is_lazy_continuation:
                self.builder.append(self.paragraph_break)

            return

        if export_mode == MarkdownEmptyParagraphExportMode.MarkdownHardLineBreak:
            if self.is_in_cell:
                # &nbsp
                self.builder.append('\u00A0')
            else:
                html_line_break = MarkdownParagraphWriter._MarkdownParagraphWriter__html_line_break

                # If after an empty paragraph goes node that can be a lazy continuation for this last
                # empty paragraph, then when we write Markdown hard line break '\' character,
                # it is displayed 'as is' instead of making line break. So we need to write
                # HTML <br> tag instead.
                if self.is_last_empty_paragraph and not self.is_lazy_continuation:
                    break_str = html_line_break
                else:
                    break_str = "\\"

                self.builder.append(break_str)

                if self.is_first_empty_paragraph and (break_str != html_line_break):
                    self.builder.append(self.paragraph_break)
                    self.builder.append(break_str)

    def write_fenced_code_closing(self) -> None:
        # Fenced code is not allowed inside cell.
        if self.is_in_cell:
            return

        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        self.builder.append(self.paragraph_break)
        self.builder.append(self._MarkdownParagraphWriter__styles_markers)
        self.builder.append(MarkdownParagraphWriter._MarkdownParagraphWriter__fenced_code_delimiter)

    def write_fenced_code_opening(self) -> None:
        # Fenced code is not allowed inside cell.
        if self.is_in_cell:
            return

        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        self.builder.append(self._MarkdownParagraphWriter__styles_markers)
        self.builder.append(MarkdownParagraphWriter._MarkdownParagraphWriter__fenced_code_delimiter)
        if len(self.fenced_code_info_string) > 0:
            self.builder.append(' ')
        self.builder.append(self.fenced_code_info_string)
        self.builder.append(self.paragraph_break)

    def write_html_heading(self, isOpen: bool) -> None:
        from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter import MarkdownParagraphWriter

        if isOpen:
            template = MarkdownParagraphWriter._MarkdownParagraphWriter__html_heading_open
        else:
            template = MarkdownParagraphWriter._MarkdownParagraphWriter__html_heading_close
        self.builder.append(template.format(self.atx_heading_level))

    def write_setext_heading(self) -> None:
        # SetextHeading is not allowed inside cell.
        if self.is_in_cell:
            return

        self.builder.append(self.paragraph_break)

        # There should not be a non-blank list item markers in SetextHeading opening sequence.
        if self.has_direct_list_label:
            for j in range(_utf16_length(self.direct_list_label) - 1):
                self._MarkdownParagraphWriter__styles_markers[
                    self._MarkdownParagraphWriter__direct_list_label_position + j] = ' '

        self.builder.append(self._MarkdownParagraphWriter__styles_markers)
        self.builder.append(
            markdownutil.level_to_setext_heading_char(self.setext_heading_level),
            self._MarkdownParagraphWriter__content_lines.max_length)

    def write_styles_markers(self, contentLine: StringBuilder) -> None:
        if stringutil.contains_only_whitespaces(contentLine):
            # Do not write list marker for empty line.
            if len(self.list_styles_labels) > 0:
                styles_markers = self._MarkdownParagraphWriter__styles_markers.to_string(
                    0, self.first_list_style_label_position)
            elif self.has_direct_list_label:
                styles_markers = self._MarkdownParagraphWriter__styles_markers.to_string(
                    0, self._MarkdownParagraphWriter__styles_markers.length - _utf16_length(self.direct_list_label))
            else:
                styles_markers = self._MarkdownParagraphWriter__styles_markers.to_string()

            # Do not write an extra spaces at the very end of styles markers for empty content line.
            self.builder.append(styles_markers.rstrip())
        else:
            self.builder.append(self._MarkdownParagraphWriter__styles_markers)