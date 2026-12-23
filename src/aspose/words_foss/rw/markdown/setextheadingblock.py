from __future__ import annotations
from aspose.words_foss.rw.markdown.headingblock import HeadingBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
    from aspose.words_foss.rw.markdown import markdownutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class SetextHeadingBlock(HeadingBlock):
    Heading1Char: str = "="
    Heading2Char: str = "-"

    def __init__(self) -> None:
        super().__init__()
        self.__original_opening_indentation = None

    def apply_opening_indentation(self, block: Block) -> None:
        self.__original_opening_indentation = self.opening_indentation
        self.opening_indentation = block.opening_indentation

    @staticmethod
    def can_set_content(inlineContainer: InlineContainerBlock) -> bool:
        # A SetextHeading opening sequence MUST be at the same nesting level as its content if it is inside a Quote.
        if inlineContainer.is_in_quote and (inlineContainer.get_parent(BlockType.Quote, True) is not None):
            return False

        # A SetextHeading opening sequence can constitute a SetextHeading
        # with a list item only when it falls into this list item too.
        list_item_block = inlineContainer.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)
        if list_item_block is not None and list_item_block.action != BlockAction.ReparseListItem:
            return False

        return True

    @property
    def indentation(self) -> int:
        indentation = self.opening_indentation_length
        if len(self.content_lines) > 0:
            content_line = self.content_lines[0]
            non_whitespace_index = stringutil.index_of_non_whitespace(content_line)
            if non_whitespace_index != -1:
                indentation += markdownutil.get_length(content_line[0:non_whitespace_index])

        return indentation

    def is_opening_char(self, c: str) -> bool:
        return (c == SetextHeadingBlock.Heading1Char) or (c == SetextHeadingBlock.Heading2Char)

    @property
    def length(self) -> int:
        return len(self.original_opening_indentation) + len(self.opening)

    @property
    def original_opening_indentation(self) -> str:
        if self.__original_opening_indentation is None:
            return self.opening_indentation
        return self.__original_opening_indentation

    def set_content(self, inlineContainer: InlineContainerBlock) -> None:
        self.content_lines.extend(inlineContainer.content_lines)

        self.apply_opening_indentation(inlineContainer)

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if self.opening_indentation_length > Block.MaxIndentationLength:
            return False

        if len(self.opening) == 0:
            return False

        # It is not allowed to have different characters in opening sequence.
        opening_char = self.opening[0]
        for i in range(1, len(self.opening)):
            if self.opening[i] != opening_char:
                return False

        # SetextHeading MUST not have anything after opening sequence.
        if not stringutil.contains_only_whitespaces(self.content_line) or not stringutil.contains_only_whitespaces(self.closing):
            return False

        # SetextHeading MUST have a content. So, set an initial state to exclude this block
        # from a markdown document tree until it is empty.
        self.action = BlockAction.Exclude

        self.level = 1 if opening_char == SetextHeadingBlock.Heading1Char else 2

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.SetextHeading