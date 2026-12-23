from __future__ import annotations
from aspose.words_foss.rw.markdown.block import Block
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.foundation.base import stringutil
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class BlankLineBlock(Block):
    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.None_

    def is_indentation_char(self, c: str) -> bool:
        return False

    def try_append(self, block: Block) -> bool:
        # The blank line is always closed, so it cannot be appended.
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        # Check if this is EndOfLine.
        if start > 0 and start == len(txtLine):
            return False

        return stringutil.contains_only_whitespaces(self.content_line)

    @property
    def type_(self) -> BlockType:
        return BlockType.BlankLine