from __future__ import annotations
from aspose.words_foss.rw.markdown.linktextdelimiter import LinkTextDelimiter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')


class LinkTextClosingDelimiter(LinkTextDelimiter):
    Character: str = ']'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return not self.is_not_included

    def can_be_opening_for(self, other: Delimiter) -> bool:
        return False

    @property
    def has_collapsed_link_text(self) -> bool:
        if self.prev_node is None or self.prev_node.is_not_included or self.prev_node.prev_node is None:
            return False

        prev_delimiter: Delimiter = self.prev_node.prev_node
        if prev_delimiter.type_ != DelimiterType.LinkTextClosing or not prev_delimiter.is_linked:
            return False

        return prev_delimiter.end + 2 == self.end

    @property
    def has_link_destination(self) -> bool:
        if self.next_node is None or self.next_node.is_not_included:
            return False

        next_delimiter: Delimiter = self.next_node
        if next_delimiter.type_ != DelimiterType.LinkDestinationOpening or not next_delimiter.is_linked:
            return False

        return next_delimiter.start - 1 == self.end

    @property
    def has_reference_link_text(self) -> bool:
        if self.next_node is None or self.next_node.is_not_included:
            return False

        next_delimiter: Delimiter = self.next_node
        if next_delimiter.type_ != DelimiterType.LinkTextOpening or not next_delimiter.is_linked:
            return False

        return next_delimiter.start - 1 == self.end

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.LinkTextClosing