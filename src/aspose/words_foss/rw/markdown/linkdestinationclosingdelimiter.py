from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.linkdestinationdelimiter import LinkDestinationDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class LinkDestinationClosingDelimiter(LinkDestinationDelimiter):
    Character: str = ')'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return not self.is_not_included

    def can_be_opening_for(self, other: Delimiter) -> bool:
        return False

    @property
    def has_link_text(self) -> bool:
        return bool(self.is_linked and self.linked_delimiter.has_link_text)

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.LinkDestinationClosing