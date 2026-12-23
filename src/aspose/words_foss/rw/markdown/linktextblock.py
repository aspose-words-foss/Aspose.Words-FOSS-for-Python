from __future__ import annotations
from aspose.words_foss.rw.markdown.linktextclosingdelimiter import LinkTextClosingDelimiter
from aspose.words_foss.rw.markdown.linktextopeningdelimiter import LinkTextOpeningDelimiter
from aspose.words_foss.rw.markdown.referenceblock import ReferenceBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown import markdownutil
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class LinkTextBlock(ReferenceBlock):
    OpeningDelimiter: str = LinkTextOpeningDelimiter.Character
    ClosingDelimiter: str = LinkTextClosingDelimiter.Character

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @staticmethod
    def is_valid(opening: Delimiter, closing: Delimiter) -> bool:

        return markdownutil.are_balanced(
            opening,
            closing,
            LinkTextBlock.OpeningDelimiter,
            LinkTextBlock.ClosingDelimiter,
        )

    @property
    def opening_string_delimiter(self) -> str:
        return "["

    def try_append(self, block: Block) -> bool:

        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.LinkText