from __future__ import annotations
from aspose.words_foss.rw.markdown.delimiter import Delimiter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
else:
    DelimiterPriority = _lazy_import(globals(), 'DelimiterPriority', 'aspose.words_foss.rw.markdown.delimiterpriority', 'DelimiterPriority')


class AutoLinkDelimiter(Delimiter):
    __max_length: int = 1

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset, self.__max_length)

    @property
    def max_linked_length(self) -> int:
        return 1

    @property
    def priority(self) -> DelimiterPriority:
        return DelimiterPriority.AutoLink

    def to_block(self) -> Block:
        from aspose.words_foss.rw.markdown.autolinkinlineblock import AutolinkInlineBlock
        return AutolinkInlineBlock()

    @property
    def unlink_priority(self) -> DelimiterPriority:
        return DelimiterPriority.Highest