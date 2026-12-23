from __future__ import annotations
from aspose.words_foss.rw.markdown.markdownutil import SoftLineBreakChar
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')


class MarkdownReaderContext_partial_part_6:

    @staticmethod
    def is_table(block: Block) -> bool:
        if block is None:
            return False

        if block.type_ == BlockType.Table:
            return True

        if (block.type_ == BlockType.HtmlTag) and block.is_table:
            return True

        return False

    def open(self, block: Block) -> None:
        from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext

        block_type = block.type_

        if block_type == BlockType.HtmlTag:
            # WORDSNET-27290 Implemented loading of HTML inlines.
            # WORDSNET-28605 Implemented loading HTML tables (and actually other HTML tags).
            if self.is_in_html or not self.open_html_inline(block):
                tag_name = block.tag_name
                if MarkdownReaderContext._MarkdownReaderContext__known_html_tag_names.contains(tag_name):
                    if not block.is_self_closing:
                        self.inc_html_tags_start_count(tag_name)
                    self._MarkdownReaderContext__html_builder.append(block.raw_text)
                else:
                    text = block.raw_text.replace(SoftLineBreakChar, ' ')
                    self._MarkdownReaderContext__builder.write(text)

        elif block_type == BlockType.Quote:
            # We MUST separate sibling Quotes with an empty paragraph. Otherwise, we will not be able to understand
            # they are different Quotes in our model.
            if ((block.parent.type_ == BlockType.Document) and
                    (self._MarkdownReaderContext__last_closed_block is not None) and
                    (self._MarkdownReaderContext__last_closed_block.type_ == BlockType.Quote)):
                self._MarkdownReaderContext__builder.writeln()
                self._MarkdownReaderContext__builder.paragraph_format.style = \
                    self.fetch_style("Normal", StyleType.Paragraph)

        elif block_type in (BlockType.Paragraph,
                            BlockType.IndentedCode,
                            BlockType.HorizontalRule,
                            BlockType.FencedCode,
                            BlockType.SetextHeading,
                            BlockType.AtxHeading):
            if self._MarkdownReaderContext__footnote is not None:
                self.start_footnote_paragraph()

        elif block_type == BlockType.Table:
            # Separate sibling Tables with an empty paragraph.
            if self.is_table(self._MarkdownReaderContext__last_closed_block):
                self._MarkdownReaderContext__builder.writeln()

            # WORDSNET-26451 Reset style to 'Normal' for each newly started table.
            self._MarkdownReaderContext__builder.paragraph_format.style = \
                self.fetch_style("Normal", StyleType.Paragraph)

        elif block_type == BlockType.Cell:
            cell = self._MarkdownReaderContext__builder.insert_cell()
            para_pr = cell.first_paragraph.para_pr
            para_pr.alignment = block.alignment
            # There cannot be lists in a markdown table.
            self.remove_list(para_pr)

        elif block_type == BlockType.InlineCode:
            style_name = MarkdownReaderContext.get_inline_code_style_name(block)
            style = self.fetch_style(style_name, StyleType.Character)
            self._MarkdownReaderContext__builder.font.style = style
            MarkdownReaderContext.decorate_inline_code(style)

        elif block_type == BlockType.LinkText:
            link_destination_block = block.link_destination_block
            if link_destination_block is not None:
                self._MarkdownReaderContext__builder.font.style = \
                    self._MarkdownReaderContext__builder.document.styles.get_by_sti(
                        StyleIdentifier.Hyperlink, True)
                field_code = FieldCodeHyperlink(
                    uriutil.get_address(link_destination_block.uri),
                    uriutil.get_sub_address(link_destination_block.uri),
                    link_destination_block.title,
                    '',
                    block.definition_label,
                    False)
                self._MarkdownReaderContext__builder.start_hyperlink(field_code)

        elif block_type == BlockType.Autolink:
            self._MarkdownReaderContext__builder.font.style = \
                self._MarkdownReaderContext__builder.document.styles.get_by_sti(
                    StyleIdentifier.Hyperlink, True)

        elif block_type == BlockType.BoldInline:
            self._MarkdownReaderContext__builder.bold = True
            self._MarkdownReaderContext__bold_count += 1

        elif block_type == BlockType.ItalicInline:
            self._MarkdownReaderContext__builder.italic = True
            self._MarkdownReaderContext__italic_count += 1

        elif block_type == BlockType.Strikethrough:
            self._MarkdownReaderContext__builder.font.strike_through = True
            self._MarkdownReaderContext__strikethrough_count += 1

        elif block_type == BlockType.Underline:
            self._MarkdownReaderContext__builder.font.underline = Underline.Single
            self._MarkdownReaderContext__underline_count += 1

        elif block_type == BlockType.FootnoteReference:
            self._MarkdownReaderContext__footnote = \
                self._MarkdownReaderContext__builder.insert_footnote(FootnoteType.Footnote, "", None)
            # Now we need to write definition paragraphs of the footnote.
            # Thus save formatting of the current parent paragraph of the footnote
            # to restore it after all definitions are written and we will continue
            # to write the interrupted parent paragraph of the footnote.
            self.save_current_formatting()
            # Clear current formatting in order to avoid its influence on definition paragraphs.
            self.clear_formatting()

        self._MarkdownReaderContext__last_opened_block = block