from __future__ import annotations
import re

from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorbase import MarkdownDetectorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance import MarkdownFeatureSignificance
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType
else:
    MarkdownFeatureSignificance = _lazy_import(globals(), 'MarkdownFeatureSignificance', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance', 'MarkdownFeatureSignificance')
    MarkdownFeatureType = _lazy_import(globals(), 'MarkdownFeatureType', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype', 'MarkdownFeatureType')


class HeadingDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__setext_heading_regex: re.Pattern[str] = re.compile(r"^[ >]*(=+|-+)\s*$")
        self.__atx_heading_regex: re.Pattern[str] = re.compile(r"^[ >]*\#{1,6}\s.*$")

    def detect(self, context: MarkdownDetectorContext) -> bool:
        # Check for AtxHeading.
        if self.__atx_heading_regex.search(context.line) is not None:
            self.count += 1
            return True

        # Check for SetextHeading.
        # If previous line contains features that breaks paragraph, then current line cannot be a SetextHeading.
        if not context.is_prev_para_broken and self.__setext_heading_regex.search(context.line) is not None:
            self.count += 1
            return True

        return False

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Low

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.Heading