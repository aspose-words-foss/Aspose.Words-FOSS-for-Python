from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.linktextdelimiter import LinkTextDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from aspose.words_foss.rw.markdown.linktextopeningdelimiter import LinkTextOpeningDelimiter
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class FootnoteOpeningDelimiter(LinkTextDelimiter):
    Character: str = '^'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return False

    def can_be_opening_for(self, other: Delimiter) -> bool:
        from aspose.words_foss.rw.markdown.footnotereferenceblock import FootnoteReferenceBlock

        return (other is not None
                and other.type_ == DelimiterType.LinkTextClosing
                and not self.is_not_included
                and FootnoteReferenceBlock.is_valid(self, other))

    @property
    def link_text_opening(self) -> LinkTextOpeningDelimiter:
        prev = self.prev_node
        if prev is None or prev.is_not_included:
            return None
        if prev.type_ != DelimiterType.LinkTextOpening:
            return None
        if prev.start + 1 != self.end:
            return None
        return prev

    def to_block(self) -> Block:
        from aspose.words_foss.rw.markdown.footnotereferenceblock import FootnoteReferenceBlock

        return FootnoteReferenceBlock()

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.FootnoteOpening