from __future__ import annotations
from aspose.words_foss.rw.markdown.codeblockbase import CodeBlockBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')


class FencedCodeBlock(CodeBlockBase):
    __min_opening_length: int = 3

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.__info: str = ""

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    @property
    def info(self) -> str:
        return self.__info

    def is_opening_char(self, c: str) -> bool:
        return c == '`' or c == '~'

    def try_append(self, block: Block) -> bool:
        kind = block.type_
        if kind == BlockType.FencedCode:
            # We can append closing code fence of the same type as the code block began with
            # (backticks or tildes), and with at least as many backticks or tildes as the opening code fence.
            if len(block.opening) < len(self.opening) or self.opening[0] != block.opening[0]:
                block.action = BlockAction.Exclude
                return False

            # A closing code fence can be followed only by spaces.
            if len(block.__info) > 0:
                block.action = BlockAction.Exclude
                return False

            # This is a valid Closing fence that closes FencedCode.
            self.close()
            return True

        if kind in (
            BlockType.IndentedCode,
            BlockType.AtxHeading,
            BlockType.SetextHeading,
            BlockType.Quote,
            # WORDSNET-26214 ListItems can be inside FencedCode as well.
            BlockType.BulletListItem,
            BlockType.OrderedListItem,
            # WORDSNET-27291 HorizontalRule can be inside FencedCode.
            BlockType.HorizontalRule,
            BlockType.FootnoteDefinition,
        ):
            # All blocks are allowed inside a FencedCode. But they should be treated as a simple text.
            # The easiest way to achieve this, is to skip it now and process the block as a regular paragraph later.
            block.action = BlockAction.Exclude
            return False

        if kind in (BlockType.BlankLine, BlockType.Paragraph):
            self.content_lines.append(
                stringutil.trim_start(block.content_line, self.opening_indentation_length))
            self.open_parent_quotes()
            return True

        return CodeBlockBase.try_append(self, block)

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if len(self.opening) < self.__min_opening_length:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        # All the characters in the fence sequence must be the same.
        if stringutil.index_of_not_equal_to(self.opening, self.opening[0], 1) != -1:
            return False

        # Fences with backtick can contain backticks only in Opening.
        if self.opening[0] == '`' and '`' in self.content_line:
            return False

        self.__info = self.content_line.lstrip()
        info_end = stringutil.index_of_whitespace(self.__info)
        if info_end != -1:
            self.__info = self.__info[:info_end]

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.FencedCode