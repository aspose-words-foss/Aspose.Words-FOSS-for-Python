from __future__ import annotations
from aspose.words_foss.rw.markdown.codeblockbase import CodeBlockBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')


class IndentedCodeBlock(CodeBlockBase):
    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_inline_text(self) -> str:
        return super().get_inline_text().rstrip(self.LineSeparator)

    def get_left_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    @property
    def indentation(self) -> int:
        return self.opening_length + self.content_line_indentation_length

    def is_opening_char(self, c: str) -> bool:
        return c == " " or c == "\t"

    @property
    def opening_search_limit(self) -> int:
        return self.MaxIndentationLength + 1

    def try_append(self, block: Block) -> bool:
        block_type = block.type_
        if block_type == BlockType.Paragraph:
            # Paragraph interrupts IndentedCode.
            return False
        if block_type == BlockType.IndentedCode:
            self.content_lines.append(block.content_line)
            self.open_parent_quotes()
            return True
        if block_type == BlockType.BlankLine:
            # We can append blank line inside Quote only when both blocks are in Quotes.
            if self.is_in_quote:
                # Otherwise interrupt parent Quotes.
                if self.get_parent(BlockType.Quote, False) is None:
                    self.close_parents(BlockType.Quote)
                    return False

                self.open_parent_quotes()

            # BlankLines are allowed inside IndentedCode.
            self.content_lines.append(
                stringutil.trim_start(block.content_line, self.MaxIndentationLength + 1)
            )
            return True
        return super().try_append(block)

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if self.opening_length <= self.MaxIndentationLength:
            return False

        if stringutil.contains_only_whitespaces(self.content_line):
            return False

        self.content_lines.append(self.content_line)

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.IndentedCode