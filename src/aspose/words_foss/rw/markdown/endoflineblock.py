from __future__ import annotations
from typing import cast

from aspose.words_foss.rw.markdown.block import Block
from aspose.words_foss.rw.markdown.paragraphblock import ParagraphBlock
from aspose.words_foss.rw.markdown.tableblock import TableBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.setextheadingblock import SetextHeadingBlock
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    SetextHeadingBlock = _lazy_import(globals(), 'SetextHeadingBlock', 'aspose.words_foss.rw.markdown.setextheadingblock', 'SetextHeadingBlock')


class EndOfLineBlock(Block):
    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.None_

    def is_indentation_char(self, c: str) -> bool:
        return False

    def try_append(self, block: Block) -> bool:
        block_type = block.type_

        if block_type == BlockType.EndOfLine:
            # When we try to append one EOL to another and there is a closed Quote,
            # it means we have encountered an empty Quote. It has some special cases for
            # blocks that can be `lazy continued`.
            closed_quote = self.get_parent(BlockType.Quote, False)
            if closed_quote is not None:
                from aspose.words_foss.rw.markdown.indentedcodeblock import IndentedCodeBlock

                indented_code_block = closed_quote.last
                if isinstance(indented_code_block, IndentedCodeBlock):
                    indented_code_block.content_lines.append(block.content_line)
                    self.open_parents(BlockType.Quote)
                    return True

                para_block = cast(
                    ParagraphBlock,
                    closed_quote.get_deepest_opened_child_block(BlockType.Paragraph),
                )
                if para_block is not None:
                    para_block.close()

                self.invert_parents(BlockType.Quote)

            return False

        if block_type == BlockType.SetextHeading:
            # A Setext heading can be constituted only from a paragraph block.
            if self.parent.type_ == BlockType.Paragraph and SetextHeadingBlock.can_set_content(
                cast(ParagraphBlock, self.parent)
            ):
                block.action = BlockAction.None_

            return False

        if block_type == BlockType.Table:
            # The row of table can be instantiated only from a paragraph block.
            if self.parent.type_ != BlockType.Paragraph:
                return False

            paragraph = cast(ParagraphBlock, self.parent)
            table_block = cast(TableBlock, block)
            if table_block.is_valid(paragraph):
                # The following allows the table to be appended to the parent
                # paragraph (which will be converted to a row block).
                block.action = BlockAction.None_
                return False

            # If the table is not valid due to it is inside a Quote and previous paragraph is multiline,
            # then we need to move last added line of the paragraph out of the Quote.
            # Otherwise, the table becomes valid.
            if paragraph.is_in_quote:
                # Check if the table is at the same Quote level and paragraph is multiline.
                parent_quote = paragraph.get_parent(BlockType.Quote)
                last_content_line_index = len(paragraph.content_lines) - 1
                if not parent_quote.is_opened and last_content_line_index > 0:
                    from aspose.words_foss.rw.markdown.quoteblock import QuoteBlock

                    parent_quote.close_children()
                    # We should move out of the Quote the last content line
                    # to disallow it to constitute a table (if we here, then this is not valid).
                    container_block = paragraph.get_topmost_parent(BlockType.Quote, False).parent

                    # Create new paragraph and move there last content line of previous paragraph.
                    new_paragraph = ParagraphBlock()
                    new_paragraph.try_parse(paragraph.content_lines[last_content_line_index], 0)
                    container_block.add(new_paragraph).close()
                    paragraph.content_lines.pop(last_content_line_index)

                    # All parent Quotes should be repeated to place a new paragraph (that will be
                    # parsed from this not valid table) into an appropriate nesting level of Quote.
                    cur_quote = parent_quote
                    while cur_quote is not None:
                        container_block = container_block.add(QuoteBlock())
                        cur_quote = cur_quote.get_parent(BlockType.Quote, False)

            return False

        if block_type == BlockType.Quote:
            # Count a nesting level of the quote being appended.
            quote = self.get_topmost_parent(BlockType.Quote, True)
            if quote is not None:
                quote.close()

                # To be the same Quote there should not be any other parent blocks (for example, List blocks).
                parent = quote.parent
                if parent.type_ == BlockType.Quote and parent.is_opened:
                    quote.close_children()
                    return False

                if (parent.type_ == BlockType.BulletListItem or parent.type_ == BlockType.OrderedListItem) and (
                    parent.action != BlockAction.ReparseListItem
                ):
                    quote.close_children()
                    return False

                return True

            self.open_parents(BlockType.Quote)
            return False

        # We invert states of parent Quotes to allow append blocks
        # into an appropriate nested Quote level, if any.
        self.invert_parents(BlockType.Quote)

        # Also close all child blocks of Quote, except of paragraph as it can be lazy continued.
        closed_quote = self.get_topmost_parent(BlockType.Quote, False)
        if closed_quote is not None:
            closed_quote.close_children_non_inclusive(BlockType.Paragraph)

        # This is a very simplified processing till complex blocks nesting, such as Quotes
        # or Lists with Footnotes, is handled.
        if block_type == BlockType.Paragraph and self.parent.type_ == BlockType.FootnoteDefinition:
            self.parent.close()

        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        return start == len(txtLine)

    @property
    def type_(self) -> BlockType:
        return BlockType.EndOfLine