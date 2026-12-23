from __future__ import annotations
from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.listitemblock import ListItemBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.rowblock import RowBlock
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    RowBlock = _lazy_import(globals(), 'RowBlock', 'aspose.words_foss.rw.markdown.rowblock', 'RowBlock')


class ParagraphBlock(InlineContainerBlock):
    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Leaf

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_left_indentation(self, txtLine: str, start: int) -> str:
        return ""

    @staticmethod
    def get_list_in_reparse_state(startBlock: Block) -> ListItemBlock:
        if startBlock.has_type(BlockType.BulletListItem, BlockType.OrderedListItem):
            list_item = startBlock
        else:
            list_item = startBlock.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)

        while list_item is not None:
            if list_item.action == BlockAction.ReparseListItem:
                return list_item

            list_item = list_item.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)

        return None

    def get_opening(self, txtLine: str, start: int) -> str:
        return ""

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    @property
    def indentation(self) -> int:
        return self.content_line_indentation_length

    def try_append(self, block: Block) -> bool:
        block_type = block.type_

        if block_type == BlockType.SetextHeading:
            # If content was successfully set to a SetextHeading block, then this paragraph is actually
            # a content of the SetextHeading and thus should be removed. Otherwise, this is not
            # a SetextHeading and we should try another block types.
            block.set_content(self)
            self.action = BlockAction.Remove

            self.open_parent_quotes()

            # The SetextHeading is still not added to a tree.
            return False

        elif block_type == BlockType.Table:

            text = self.content_lines[len(self.content_lines) - 1]
            block.add(RowBlock(text))
            self.content_lines.pop()
            if len(self.content_lines) == 0:
                self.action = BlockAction.Remove

            self.open_parent_quotes()

            return False

        elif block_type == BlockType.OrderedListItem:
            # In order to be attracted to a Principle of Uniformity, the spec at https://spec.commonmark.org/
            # says, that: "In order to solve of unwanted lists in paragraphs with hard-wrapped numerals, we allow
            # only lists starting with 1 to interrupt paragraphs."
            list_item = block
            if list_item.start_at != 1:
                parent_list_item = self.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)
                # The spec clause is actual for the very start of the list.
                if parent_list_item is None or (
                    not parent_list_item.is_in_list
                    and ParagraphBlock.get_list_in_reparse_state(parent_list_item) is not None
                ):
                    # This will allow list item to be re-parsed as some another
                    # block type to be a lazy continuation of the paragraph block.
                    self.open()
                    block.action = BlockAction.Exclude

            return False

        else:
            return super().try_append(block)

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        self.content_lines.append(self.content_line)

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.Paragraph