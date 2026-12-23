from __future__ import annotations
from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class HeadingBlock(InlineContainerBlock):
    def __init__(self) -> None:
        super().__init__()
        self.__level = 0

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Leaf

    @property
    def level(self) -> int:
        return self.__level

    @level.setter
    def level(self, value: int) -> None:
        self.__level = value

    def to_string(self) -> str:
        base_text = super().to_string()
        return f"{base_text}, Level={self.level}"

    def __str__(self) -> str:
        return self.to_string()

    def try_append(self, block: Block) -> bool:
        # Only inline blocks can be appended into a heading.
        if block.block_level == MarkdownBlockLevel.Inline:
            return super().try_append(block)
        return False