from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.cellblock import CellBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.rowblock import RowBlock
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    CellBlock = _lazy_import(globals(), 'CellBlock', 'aspose.words_foss.rw.markdown.cellblock', 'CellBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    RowBlock = _lazy_import(globals(), 'RowBlock', 'aspose.words_foss.rw.markdown.rowblock', 'RowBlock')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.paragraphblock import ParagraphBlock


class TableBlock(ContainerBlock):
    def __init__(self) -> None:
        super().__init__()
        self.__delimiter_row: RowBlock = RowBlock()

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    @property
    def columns_count(self) -> int:
        return self.__delimiter_row.count

    @property
    def delimiter_row(self) -> RowBlock:
        return self.__delimiter_row

    @property
    def indentation(self) -> int:
        return self.__delimiter_row.indentation

    def is_opening_char(self, c: str) -> bool:
        return (c == CellBlock.SeparatorChar or
                c == CellBlock.ContentChar or
                c == CellBlock.AlignmentChar or
                c == ' ')

    def is_valid(self, paragraphBlock: 'ParagraphBlock') -> bool:
        lines = paragraphBlock.content_lines
        if len(lines) == 0:
            return False

        # Table can be inside a Quote, but it has some restrictions.
        if paragraphBlock.is_in_quote:
            # The paragraph can not be multiline.
            if len(lines) > 1:
                return False

            # All rows must be at the same Quote level.
            if paragraphBlock.get_parent(BlockType.Quote, True) is not None:
                return False

        text = lines[len(lines) - 1]

        # The number of cols must be equal.
        if self.__delimiter_row.count != len(RowBlock.parse(text)):
            return False

        return True

    @property
    def length(self) -> int:
        return self.__delimiter_row.length

    def try_append(self, block: Block) -> bool:
        kind = block.type_
        if kind == BlockType.Paragraph:
            row = RowBlock(block.content_lines[0])
            if row.is_empty:
                return False

            self.add(row)
            return True

        if kind == BlockType.Row:
            self.add(block)
            return True

        if kind == BlockType.EndOfLine:
            self.add(block).open_parents(BlockType.Quote)
            return True

        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.__delimiter_row.try_parse(txtLine, start):
            return False

        # The table must have at least header and delimiter rows.
        # Until they are recognized, lets exclude table block from processing.
        self.action = BlockAction.Exclude

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.Table