from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.cellblock import CellBlock
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    CellBlock = _lazy_import(globals(), 'CellBlock', 'aspose.words_foss.rw.markdown.cellblock', 'CellBlock')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class RowBlock(ContainerBlock):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, text: str, /) -> None: ...
    def __init__(self, text: str = ..., /) -> None:
        super().__init__()
        if text is ...:
            return
        cells = RowBlock.parse(text)
        for cell in cells:
            self.add(cell)

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    def is_opening_char(self, c: str) -> bool:
        return (c == CellBlock.SeparatorChar or c == CellBlock.ContentChar
                or c == CellBlock.AlignmentChar or c == ' ')

    @staticmethod
    def is_valid_delimiter(cells: list[CellBlock]) -> bool:
        for cell in cells:
            if not cell.is_valid_delimiter():
                return False
        return len(cells) > 0

    @staticmethod
    def parse(text: str) -> list[CellBlock]:
        cells: list[CellBlock] = []
        cur_cell = CellBlock()
        start = 0
        while cur_cell.try_parse(text, start):
            cells.append(cur_cell)
            start += cur_cell.length - 1
            cur_cell = CellBlock()
        return cells

    @property
    def text(self) -> str:
        sb = StringBuilder()
        if self.count > 0:
            sb.append(CellBlock.SeparatorChar)
        for block in self:
            cell = block
            sb.append(cell.text)
            sb.append(CellBlock.SeparatorChar)
        return sb.to_string()

    def to_string(self) -> str:
        is_opened = "opened" if self.is_opened else "closed"
        return f"{self.type_.name} ({is_opened}): '{self.text}'"

    def __str__(self) -> str:
        return self.to_string()

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not Block.parse(self, txtLine, start):
            return False

        if len(self.content_line) > 0:
            return False

        cells = RowBlock.parse(self.opening)
        if RowBlock.is_valid_delimiter(cells):
            for cell in cells:
                self.add(cell)
            return True

        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.Row