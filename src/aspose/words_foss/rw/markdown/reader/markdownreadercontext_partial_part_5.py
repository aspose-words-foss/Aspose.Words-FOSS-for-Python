from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
    from aspose.words_foss.rw.markdown.htmltagblock import HtmlTagBlock
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    HtmlInsertOptions = _lazy_import(globals(), 'HtmlInsertOptions', 'aspose.words_foss.model.document.htmlinsertoptions', 'HtmlInsertOptions')
    HtmlTagBlock = _lazy_import(globals(), 'HtmlTagBlock', 'aspose.words_foss.rw.markdown.htmltagblock', 'HtmlTagBlock')


class MarkdownReaderContext_partial_part_5:
    def close(self, block: Block) -> None:
        t = block.type_
        if t == BlockType.Document:
            # Flush possible pending raw HTML.
            if self._MarkdownReaderContext__html_builder.length > 0:
                self._MarkdownReaderContext__builder.insert_html(
                    self._MarkdownReaderContext__html_builder.to_string())
                self._MarkdownReaderContext__html_builder.length = 0

            # When we create new Document we ensure there is at least one paragraph.
            # So, if this is still empty and there is another paragraph before,
            # we should remove this redundant paragraph created along with the Document.
            last_paragraph = self._MarkdownReaderContext__builder.document.last_section.body.last_child
            if not isinstance(last_paragraph, Paragraph):
                last_paragraph = None
            if last_paragraph is not None and not last_paragraph.has_child_nodes:
                prev_node = last_paragraph.previous_sibling
                if prev_node is not None and prev_node.node_type == NodeType.Paragraph:
                    last_paragraph.remove()
        elif t == BlockType.Quote:
            # Set Normal style back when Quote is closed.
            self._MarkdownReaderContext__builder.paragraph_format.style = self.fetch_style("Normal", StyleType.Paragraph)
        elif t in (BlockType.Paragraph, BlockType.HorizontalRule, BlockType.AtxHeading,
                   BlockType.SetextHeading, BlockType.IndentedCode, BlockType.FencedCode):
            if self._MarkdownReaderContext__last_opened_block is not None:
                # Check previous opened is not a HTML <p> or <h0>-<h9>.
                html_block = self._MarkdownReaderContext__last_opened_block
                if not isinstance(html_block, HtmlTagBlock):
                    html_block = None
                if html_block is None or not html_block.is_para_or_heading:
                    self.apply_formatting(
                        self._MarkdownReaderContext__builder.current_paragraph.para_pr, block)

            self.start_new_para()
        elif t == BlockType.Table:
            self._MarkdownReaderContext__builder.end_table()
            # There cannot be lists in a markdown table, so lets remove it
            # to avoid influences of possible previous list.
            self.remove_list(self._MarkdownReaderContext__builder.current_paragraph.para_pr)
        elif t == BlockType.Row:
            row = block
            parent_table = row.get_parent(BlockType.Table)
            # The spec says that if there are a number of cells fewer than the number of cells
            # in the header row, empty cells are inserted.
            for i in range(row.count, parent_table.columns_count):
                cell = self._MarkdownReaderContext__builder.insert_cell()
                cell.first_paragraph.para_pr.alignment = parent_table.delimiter_row[i].alignment

            self._MarkdownReaderContext__builder.end_row()
        elif t == BlockType.LinkText:
            link_text = block
            if link_text.link_destination_block is not None:
                self._MarkdownReaderContext__builder.end_hyperlink()
                self._MarkdownReaderContext__builder.font.style = self._MarkdownReaderContext__builder.document.styles.get_by_sti(StyleIdentifier.DefaultParagraphFont, True)
        elif t in (BlockType.Autolink, BlockType.InlineCode):
            self._MarkdownReaderContext__builder.font.style = self._MarkdownReaderContext__builder.document.styles.get_by_sti(StyleIdentifier.DefaultParagraphFont, True)
        elif t == BlockType.BoldInline:
            self._MarkdownReaderContext__bold_count -= 1
            self._MarkdownReaderContext__builder.bold = self._MarkdownReaderContext__bold_count > 0
        elif t == BlockType.ItalicInline:
            self._MarkdownReaderContext__italic_count -= 1
            self._MarkdownReaderContext__builder.italic = self._MarkdownReaderContext__italic_count > 0
        elif t == BlockType.Strikethrough:
            self._MarkdownReaderContext__strikethrough_count -= 1
            self._MarkdownReaderContext__builder.font.strike_through = self._MarkdownReaderContext__strikethrough_count > 0
        elif t == BlockType.Underline:
            self._MarkdownReaderContext__underline_count -= 1
            if self._MarkdownReaderContext__underline_count == 0:
                self._MarkdownReaderContext__builder.font.underline = Underline.None_
        elif t == BlockType.FootnoteReference:

            self._MarkdownReaderContext__builder.move_to(self._MarkdownReaderContext__footnote.parent_paragraph)
            self._MarkdownReaderContext__footnote = None
            # We wrote footnote definition paragraphs and ready to continue to write the rest
            # of interrupted parent paragraph of the footnote. So, restore its formatting.
            self.restore_formatting()
        elif t == BlockType.HtmlTag:
            html_tag_block = block

            # WORDSNET-28605 Implemented loading HTML tables.
            if self.is_in_html:
                self._MarkdownReaderContext__html_builder.append(html_tag_block.raw_text)
            elif not self.close_html_inline(html_tag_block):
                self._MarkdownReaderContext__builder.write(html_tag_block.raw_text)

            self.dec_html_tags_start_count(html_tag_block.tag_name)

            if self.html_tags_started_count == 0 and self._MarkdownReaderContext__html_builder.length > 0:
                self._MarkdownReaderContext__builder.insert_html(
                    self._MarkdownReaderContext__html_builder.to_string(),
                    HtmlInsertOptions.RemoveLastEmptyParagraph)
                self._MarkdownReaderContext__html_builder.length = 0

        self._MarkdownReaderContext__last_closed_block = block