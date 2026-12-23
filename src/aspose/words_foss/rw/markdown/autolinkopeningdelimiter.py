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


class AutoLinkOpeningDelimiter(AutoLinkDelimiter):
    Character: str = '<'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return False

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if self.is_not_included:
            return False

        if other.type_ != DelimiterType.AutoLinkClosing:
            return False

        from aspose.words_foss.rw.markdown.autolinkinlineblock import AutolinkInlineBlock
        return AutolinkInlineBlock.is_valid(self, other)

    def get_potential_opening_backward(self) -> Delimiter:
        return None

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.AutoLinkOpening