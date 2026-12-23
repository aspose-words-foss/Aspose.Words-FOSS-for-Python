from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.autolinkdelimiter import AutoLinkDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class AutoLinkClosingDelimiter(AutoLinkDelimiter):
    Character: str = '>'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return not self.is_not_included

    def can_be_opening_for(self, other: Delimiter) -> bool:
        return False

    def get_potential_opening_backward(self) -> Delimiter:
        cur_delimiter = self.prev_node
        while cur_delimiter is not None:
            # Skip removed delimiters.
            if self.is_not_included:
                cur_delimiter = cur_delimiter.prev_node
                continue

            # WORDSNET-20703 There cannot be nested AutoLinks by spec, so check it and exit if found.
            if cur_delimiter.type_ == DelimiterType.AutoLinkClosing:
                return None

            # Jump over linked delimiters with the same or greater priority.
            if (cur_delimiter.is_linked and cur_delimiter.is_closing) and (self.priority <= cur_delimiter.priority):
                linked_delimiter = cur_delimiter.linked_delimiter
                while cur_delimiter is not linked_delimiter:
                    # There cannot be nested AutoLinks by spec, so check it and exit if found.
                    if cur_delimiter.type_ == DelimiterType.AutoLinkClosing:
                        return None

                    cur_delimiter = cur_delimiter.prev_node
            else:
                if cur_delimiter.can_be_opening_for(self):
                    return cur_delimiter

            cur_delimiter = cur_delimiter.prev_node

        return None

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.AutoLinkClosing