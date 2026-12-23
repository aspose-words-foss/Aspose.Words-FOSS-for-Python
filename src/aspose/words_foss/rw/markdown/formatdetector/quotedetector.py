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


class QuoteDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__quote_regex: re.Pattern[str] = re.compile(r"^[ ]{0,3}>")
        self.__quote_level: int = 0

    def detect(self, context: MarkdownDetectorContext) -> bool:
        if context.is_prev_para_broken:
            self.__quote_level = -1

        match = self.__quote_regex.search(context.line)
        if match is not None:
            prev_quote_level = self.__quote_level
            self.__quote_level = QuoteDetector.get_quote_level(match.group(0))

            if self.__quote_level > prev_quote_level:
                self.count += 1
                return True

        return False

    @staticmethod
    def get_quote_level(txtLine: str) -> int:
        start_idx = txtLine.find(">")
        if start_idx == -1:
            return -1

        level = 0
        while (start_idx + level) < len(txtLine) and txtLine[start_idx + level] == ">":
            level += 1

        return level

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Medium

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.Quote