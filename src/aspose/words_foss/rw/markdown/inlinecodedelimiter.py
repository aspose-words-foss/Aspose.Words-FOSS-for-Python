from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.delimiter import Delimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
else:
    DelimiterPriority = _lazy_import(globals(), 'DelimiterPriority', 'aspose.words_foss.rw.markdown.delimiterpriority', 'DelimiterPriority')
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class InlineCodeDelimiter(Delimiter):
    Character: str = '`'
    __max_length: int = 2147483647

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset, self.__max_length)

    @property
    def can_be_closing(self) -> bool:
        return not self.is_not_included

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if self.type_ != other.type_:
            return False

        if self.is_not_included:
            return False

        # The lengths of opening and closing sequences of InlineCode delimiters must be equal.
        if self.length != other.length:
            return False

        # The opening of the InlineCode block must be unescaped.
        return not self.is_escaped

    @property
    def max_linked_length(self) -> int:
        return 2147483647

    @property
    def priority(self) -> DelimiterPriority:
        return DelimiterPriority.InlineCode

    def to_block(self) -> Block:
        from aspose.words_foss.rw.markdown.inlinecodeblock import InlineCodeBlock
        return InlineCodeBlock(self.length)

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.InlineCode

    @property
    def unlink_priority(self) -> DelimiterPriority:
        return DelimiterPriority.Highest