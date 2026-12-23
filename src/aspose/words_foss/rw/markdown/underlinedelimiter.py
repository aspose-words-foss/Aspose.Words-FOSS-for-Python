from __future__ import annotations
from aspose.words_foss.rw.markdown.emphasesdelimiterbase import EmphasesDelimiterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from aspose.words_foss.rw.markdown.underlineinlineblock import UnderlineInlineBlock
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')
    UnderlineInlineBlock = _lazy_import(globals(), 'UnderlineInlineBlock', 'aspose.words_foss.rw.markdown.underlineinlineblock', 'UnderlineInlineBlock')


class UnderlineDelimiter(EmphasesDelimiterBase):
    Character: str = '+'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    def can_be_opening_for(self, other: Delimiter) -> bool:
        # The length of Underline delimiter cannot be less than 2.
        if (self.length < 2) or (other.length < 2):
            return False

        return super().can_be_opening_for(other)

    @property
    def max_linked_length(self) -> int:
        return 2

    def to_block(self) -> Block:
        return UnderlineInlineBlock()

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.Underline