from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.emphasesdelimiterbase import EmphasesDelimiterBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.boldinlineblock import BoldInlineBlock
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
    from aspose.words_foss.rw.markdown.italicinlineblock import ItalicInlineBlock
else:
    BoldInlineBlock = _lazy_import(globals(), 'BoldInlineBlock', 'aspose.words_foss.rw.markdown.boldinlineblock', 'BoldInlineBlock')
    FlankingType = _lazy_import(globals(), 'FlankingType', 'aspose.words_foss.rw.markdown.flankingtype', 'FlankingType')
    ItalicInlineBlock = _lazy_import(globals(), 'ItalicInlineBlock', 'aspose.words_foss.rw.markdown.italicinlineblock', 'ItalicInlineBlock')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class EmphasesDelimiter(EmphasesDelimiterBase):
    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if not super().can_be_opening_for(other):
            return False

        # If one of the delimiters can both open and close emphasis, then the sum of the lengths of
        # the delimiter runs containing the opening and closing delimiters must not be a multiple
        # of 3 (rule #9 of the spec).
        return ((self.flanking_type != FlankingType.Both and other.flanking_type != FlankingType.Both) or
                ((self.length + other.length) % 3 != 0))

    @property
    def max_linked_length(self) -> int:
        return 2

    def to_block(self) -> Block:
        return ItalicInlineBlock() if self.length == 1 else BoldInlineBlock()