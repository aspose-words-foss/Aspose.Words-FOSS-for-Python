from __future__ import annotations
from aspose.words_foss.rw.markdown.block import Block
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class InlineBlock(Block):
    def __init__(self, text: str) -> None:
        super().__init__()
        self.parse(text, 0)

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_left_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def get_opening(self, txtLine: str, start: int) -> str:
        return ""

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def try_append(self, block: Block) -> bool:
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        return self.parse(txtLine, start)

    @property
    def type_(self) -> BlockType:
        return BlockType.Inline