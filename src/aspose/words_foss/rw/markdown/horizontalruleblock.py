from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.block import Block
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class HorizontalRuleBlock(Block):
    __min_opening_length: int = 3

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Leaf

    def is_opening_char(self, c: str) -> bool:
        return (c == '-') or (c == '_') or (c == '*') or (c == ' ')

    @property
    def is_opening_valid(self) -> bool:
        # It is allowed any number of spaces inside an opening sequence of characters.
        # But the number of non-whitespace characters MUST be not less than MinOpeningLength and
        # all non-whitespace characters MUST be the same.

        if len(self.opening) < self.__min_opening_length:
            return False

        non_whitespace_count = 0
        for c in self.opening:
            if c == ' ':
                continue

            # Note, a first opening character is always non-whitespace. Otherwise, it will be opening indentation.
            if c != self.opening[0]:
                return False

            non_whitespace_count += 1

        return non_whitespace_count >= self.__min_opening_length

    def try_append(self, block: Block) -> bool:
        # HorizontalRule is not appendable.
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        # A horizontal rule can have only an Opening and optionally OpeningIndentation.
        if len(self.content_line) > 0:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        return self.is_opening_valid

    @property
    def type_(self) -> BlockType:
        return BlockType.HorizontalRule

    def write(self, context: 'MarkdownReaderContext') -> None:
        context.open(self)
        context.builder.insert_horizontal_rule()
        context.close(self)