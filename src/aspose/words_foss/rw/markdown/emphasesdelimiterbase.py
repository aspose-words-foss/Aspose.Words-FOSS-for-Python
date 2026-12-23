from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.delimiter import Delimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
else:
    DelimiterPriority = _lazy_import(globals(), 'DelimiterPriority', 'aspose.words_foss.rw.markdown.delimiterpriority', 'DelimiterPriority')
    FlankingType = _lazy_import(globals(), 'FlankingType', 'aspose.words_foss.rw.markdown.flankingtype', 'FlankingType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class EmphasesDelimiterBase(Delimiter):
    __max_length: int = 2147483647

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset, EmphasesDelimiterBase.__max_length)

    @property
    def can_be_closing(self) -> bool:
        if self.is_not_included:
            return False

        return (self.flanking_type == FlankingType.Right) or (self.flanking_type == FlankingType.Both)

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if self.is_not_included:
            return False

        if self.type_ != other.type_:
            return False

        return (self.flanking_type == FlankingType.Left) or (self.flanking_type == FlankingType.Both)

    @property
    def is_valid(self) -> bool:
        return self.flanking_type != FlankingType.None_

    @property
    def priority(self) -> DelimiterPriority:
        return DelimiterPriority.Emphases

    @property
    def unlink_priority(self) -> DelimiterPriority:
        return DelimiterPriority.Lowest