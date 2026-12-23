from __future__ import annotations
from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class ItalicInlineBlock(ContainerBlock):
    AsteriskDelimiter: str = "*"
    UnderscoreDelimiter: str = "_"

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @property
    def text(self) -> str:
        return "".join((self.AsteriskDelimiter, super().text, self.AsteriskDelimiter))

    def try_append(self, block: Block) -> bool:
        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.ItalicInline