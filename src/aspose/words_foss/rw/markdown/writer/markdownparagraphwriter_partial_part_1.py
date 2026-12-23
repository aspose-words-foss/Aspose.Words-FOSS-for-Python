from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.rw.markdown import markdownutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class MarkdownParagraphWriter_partial_part_1:
    @property
    def builder(self) -> StringBuilder:
        return self._MarkdownParagraphWriter__writer.builder

    def escape_content_line(self, contentLine: StringBuilder) -> None:

        # WORDSNET-20408 Also ignore tables as there cannot be any other markdown features.
        if self.is_fenced_code or self.is_horizontal_rule or self.is_in_cell:
            return

        # Avoid possible indentation code.
        stringutil.trim_start(contentLine)

        # WORDSNET-20394 Skip completely empty lines as there is nothing to escape.
        if contentLine.length == 0:
            return

        if self.get_block_type(contentLine.to_string()) != BlockType.Paragraph:
            self.builder.append('\\')

    @property
    def fenced_code_info_string(self) -> str:
        if not self.is_fenced_code:
            return ""

        if self._MarkdownParagraphWriter__fenced_code_info_string is None:
            style_name = self._MarkdownParagraphWriter__fenced_code.name
            # C# Length and indices count UTF-16 code units, so work on UTF-16 LE bytes.
            units = style_name.encode("utf-16-le", "surrogatepass")
            length = len(units) // 2
            start = len(markdownutil.FencedCodeStyleName.encode("utf-16-le", "surrogatepass")) // 2
            # One dot (.) is allowed just after style name to increase readability.
            if (start < length) and (units[2 * start:2 * start + 2] == ".".encode("utf-16-le")):
                start += 1
            self._MarkdownParagraphWriter__fenced_code_info_string = units[2 * start:].decode(
                "utf-16-le", "surrogatepass")

        return self._MarkdownParagraphWriter__fenced_code_info_string

    @property
    def html_syntax_required(self) -> bool:
        for run in self._MarkdownParagraphWriter__paragraph.runs:
            # MD syntax inside html-inline is not allowed. Sup/sub emphasis works only in html-inline syntax.
            # Thus, if there are other emphases, they must also be in html-inline syntax.
            if (run.run_pr.vertical_alignment != RunVerticalAlignment.Baseline) and (
                    run.run_pr.bold.to_bool() or run.run_pr.italic.to_bool() or run.run_pr.strike_through.to_bool()):
                return True

        return False

    @property
    def is_lazy_continuation(self) -> bool:
        next_paragraph = self._MarkdownParagraphWriter__paragraph.next_sibling
        if not isinstance(next_paragraph, Paragraph):
            return False

        if next_paragraph.is_list_item:
            return False

        block_type = markdownutil.to_block_type(next_paragraph.paragraph_style)
        return (block_type == BlockType.Paragraph) or (block_type == BlockType.InlineCode)

    def to_string(self) -> str:
        sb = StringBuilder()

        style = self._MarkdownParagraphWriter__paragraph.paragraph_style
        while style is not None:
            sb.append(style.name)
            if style.style_identifier != StyleIdentifier.Normal:
                sb.append("->")

            style = style.get_base_style()

        sb.append_format(": {0}", stringutil.ellipsisize(self._MarkdownParagraphWriter__paragraph.get_text(), 50))

        return sb.to_string()