from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.linktextdelimiter import LinkTextDelimiter
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from aspose.words_foss.rw.markdown import markdownutil
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class LinkTextOpeningDelimiter(LinkTextDelimiter):
    Character: str = '['

    def __init__(self, delimiterRun: "DelimiterRun", offset: int) -> None:
        super().__init__(delimiterRun, offset)

    @property
    def can_be_closing(self) -> bool:
        return False

    def can_be_opening_for(self, other: Delimiter) -> bool:
        if other.type_ != DelimiterType.LinkTextClosing:
            return False

        if self.is_not_included:
            return False

        if self.is_image_description:
            return False

        # There cannot be nested links by spec.
        if markdownutil.get_linked_in_range(DelimiterType.LinkTextOpening, self, other) is not None:
            return False

        from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock
        return LinkTextBlock.is_valid(self, other)

    @property
    def is_image_description(self) -> bool:
        prev_node = self.prev_node
        if prev_node is None or prev_node.is_not_included:
            return False

        prev_delimiter: Delimiter = prev_node
        if prev_delimiter.type_ != DelimiterType.ImageDescriptionOpening:
            return False

        return prev_delimiter.end + 1 == self.start

    @property
    def type_(self) -> DelimiterType:
        return DelimiterType.LinkTextOpening