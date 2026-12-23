from __future__ import annotations
from aspose.words_foss.rw.markdown.headingblock import HeadingBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')


class AtxHeadingBlock(HeadingBlock):
    __min_opening_length: int = 1
    __max_opening_length: int = 6

    def is_opening_char(self, c: str) -> bool:
        return c == '#'

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if self.opening_indentation_length > Block.MaxIndentationLength:
            return False

        if (len(self.opening) < self.__min_opening_length) or (len(self.opening) > self.__max_opening_length):
            return False

        # It is allowed to have an empty content in AtxHeadings. But if it is not empty,
        # then opening sequence of # characters MUST be followed by a whitespace.
        if (len(self.content_line) > 0) and not stringutil.is_white_space(ord(self.content_line[0])):
            return False

        self.content_lines.append(self.content_line)

        self.level = len(self.opening)

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.AtxHeading