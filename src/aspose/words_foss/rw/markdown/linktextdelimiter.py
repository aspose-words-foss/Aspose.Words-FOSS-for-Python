from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.delimiter import Delimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
else:
    DelimiterPriority = _lazy_import(globals(), 'DelimiterPriority', 'aspose.words_foss.rw.markdown.delimiterpriority', 'DelimiterPriority')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class LinkTextDelimiter(Delimiter):
    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset, 1)

    @property
    def max_linked_length(self) -> int:
        return 1

    @property
    def priority(self) -> DelimiterPriority:
        return DelimiterPriority.LinkText

    def to_block(self) -> Block:
        from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock

        return LinkTextBlock()

    @property
    def unlink_priority(self) -> DelimiterPriority:
        return DelimiterPriority.Highest