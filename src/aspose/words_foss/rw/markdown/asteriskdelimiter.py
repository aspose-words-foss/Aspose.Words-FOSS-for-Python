from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.emphasesdelimiter import EmphasesDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class AsteriskDelimiter(EmphasesDelimiter):
    Character: str = '*'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.Asterisk