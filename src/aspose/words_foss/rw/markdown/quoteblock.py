from __future__ import annotations
from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.endoflineblock import EndOfLineBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    EndOfLineBlock = _lazy_import(globals(), 'EndOfLineBlock', 'aspose.words_foss.rw.markdown.endoflineblock', 'EndOfLineBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class QuoteBlock(ContainerBlock):

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_content(self, txtLine: str, start: int, end: int) -> str:
        # Quote does not have any own text as a content. Instead, it contains other
        # composite blocks that constitute its content.
        return ""

    def get_opening(self, txtLine: str, start: int) -> str:
        opening = super().get_opening(txtLine, start)
        if len(opening) > 0:
            # There can be one whitespace character after main opening sequence.
            whitespace_idx = start + len(opening)
            if whitespace_idx < len(txtLine):
                c = txtLine[whitespace_idx]
                # char.IsWhiteSpace in .NET does not count U+001C..U+001F, Python's isspace does.
                if c.isspace() and c not in "\x1c\x1d\x1e\x1f":
                    opening = f"{opening}{c}"

        return opening

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def is_opening_char(self, c: str) -> bool:
        return c == ">"

    @property
    def opening_search_limit(self) -> int:
        return 1

    def try_append(self, block: Block) -> bool:
        if block.type_ == BlockType.SetextHeading:
            # If SetextHeading has no any content, then we still can't say with certainty that this is
            # actually a heading. For example, it can be a HorizontalRule or just a regular Paragraph.
            if len(block.content_lines) > 0:
                self.add(block)

            return True

        # Anything can be added into a Quote. But we don't want BlankLines in our tree.
        block_to_append = EndOfLineBlock() if block.type_ == BlockType.BlankLine else block
        self.add(block_to_append).open_parents(BlockType.Quote)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if len(self.opening) == 0:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.Quote