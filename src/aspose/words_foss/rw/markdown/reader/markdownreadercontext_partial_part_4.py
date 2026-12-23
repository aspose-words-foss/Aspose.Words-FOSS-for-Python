from __future__ import annotations
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.htmltagblock import HtmlTagBlock
    from aspose.words_foss.rw.markdown import markdownutil
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    HtmlTagBlock = _lazy_import(globals(), 'HtmlTagBlock', 'aspose.words_foss.rw.markdown.htmltagblock', 'HtmlTagBlock')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class MarkdownReaderContext_partial_part_4:
    def open_html_inline(self, block: HtmlTagBlock) -> bool:
        tag_name = block.tag_name
        builder = self._MarkdownReaderContext__builder
        if tag_name in ("p", "h1", "h2", "h3", "h4", "h5", "h6"):
            # h1-h6 HTML elements are inline and must be at least inside InlineContainer block.
            # If this is not a very first child, then we need to cut current Paragraph and start a new one.
            if not block.is_first_child:
                last_closed_block = self._MarkdownReaderContext__last_closed_block
                last_closed_block = last_closed_block if isinstance(last_closed_block, HtmlTagBlock) else None
                if last_closed_block is None or not last_closed_block.is_para_or_heading:
                    self.apply_formatting(
                        builder.current_paragraph.para_pr,
                        self._MarkdownReaderContext__last_opened_block)
                    # There is ending paragraph already in just inserted Cell node,
                    # so no need to start a new paragraph in this case.
                    last_opened_block = self._MarkdownReaderContext__last_opened_block
                    if last_opened_block.type_ != BlockType.HtmlTag or not last_opened_block.is_cell:
                        self.start_new_para()
            self.apply_formatting(builder.current_paragraph.para_pr, block)
        elif tag_name == "i":
            builder.italic = True
            self._MarkdownReaderContext__italic_count += 1
        elif tag_name == "sup":
            builder.font.superscript = True
            self._MarkdownReaderContext__superscript_count += 1
        elif tag_name == "sub":
            builder.font.subscript = True
            self._MarkdownReaderContext__subscript_count += 1
        elif tag_name in ("strong", "b"):
            builder.bold = True
            self._MarkdownReaderContext__bold_count += 1
        elif tag_name == "u":
            builder.font.underline = Underline.Single
            self._MarkdownReaderContext__underline_count += 1
        elif tag_name in ("strike", "del", "s"):
            builder.font.strike_through = True
            self._MarkdownReaderContext__strikethrough_count += 1
        elif tag_name == "br":
            self.apply_formatting(builder.current_paragraph.para_pr, block)
            self.start_new_para()
        elif tag_name == "code":
            from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext
            style = self.fetch_style(markdownutil.InlineCodeStyleName, StyleType.Character)
            builder.font.style = style
            MarkdownReaderContext.decorate_inline_code(style)
        else:
            return False
        return True

    def restore_formatting(self) -> None:
        builder = self._MarkdownReaderContext__builder
        builder.pop_font()
        builder.pop_para_pr()
        self._MarkdownReaderContext__bold_count = self._MarkdownReaderContext__saved_bold_count
        self._MarkdownReaderContext__italic_count = self._MarkdownReaderContext__saved_italic_count
        self._MarkdownReaderContext__strikethrough_count = self._MarkdownReaderContext__saved_strikethrough_count
        self._MarkdownReaderContext__underline_count = self._MarkdownReaderContext__saved_underline_count
        self._MarkdownReaderContext__superscript_count = self._MarkdownReaderContext__saved_superscript_count
        self._MarkdownReaderContext__subscript_count = self._MarkdownReaderContext__saved_subscript_count