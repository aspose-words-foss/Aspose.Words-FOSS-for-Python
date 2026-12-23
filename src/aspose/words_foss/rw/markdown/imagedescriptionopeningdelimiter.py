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


class ImageDescriptionOpeningDelimiter(LinkTextDelimiter):
    Character: str = '!'

    def __init__(self, delimiterRun: 'DelimiterRun', offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return False

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if other.type_ != DelimiterType.LinkTextClosing:
            return False

        if self.is_not_included:
            return False

        from aspose.words_foss.rw.markdown.imagedescriptionblock import ImageDescriptionBlock
        return ImageDescriptionBlock.is_valid(self, other)

    @property
    def link_text_opening(self) -> LinkTextOpeningDelimiter:
        link_text_opening = self.next_node
        if link_text_opening is None or link_text_opening.is_not_included:
            return None

        if link_text_opening.type_ != DelimiterType.LinkTextOpening:
            return None

        if (link_text_opening.start - 1) != self.end:
            return None

        return link_text_opening

    def to_block(self) -> Block:
        from aspose.words_foss.rw.markdown.imagedescriptionblock import ImageDescriptionBlock
        return ImageDescriptionBlock()

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.ImageDescriptionOpening