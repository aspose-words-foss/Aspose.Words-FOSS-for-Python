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


class LinkDestinationOpeningDelimiter(LinkDestinationDelimiter):
    Character: str = '('

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return False

    def can_be_opening_for(self, other: Delimiter) -> bool:
        from aspose.words_foss.rw.markdown.linkdestinationblock import LinkDestinationBlock

        if other.type_ != DelimiterType.LinkDestinationClosing:
            return False

        if self.is_linked:
            return False

        if not LinkDestinationBlock.is_valid(self, other):
            return False

        link_text_closing = self.get_link_text_closing()
        if link_text_closing is None:
            return False

        if link_text_closing.is_linked:
            return True

        # Try to Link temporary this LinkDestination to raise priority of the
        # corresponding LinkText and check either it can be linked as well.
        self.link(other)
        link_text_opening = link_text_closing.get_potential_opening_backward()
        self.un_link()

        return link_text_opening is not None

    @property
    def has_link_text(self) -> bool:
        link_text_closing = self.get_link_text_closing()
        return (link_text_closing is not None) and (link_text_closing.is_linked)

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.LinkDestinationOpening