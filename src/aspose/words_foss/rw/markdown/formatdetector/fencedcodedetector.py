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


class FencedCodeDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__is_fenced_block_started: bool = False
        self.__fenced_code_start_regex: re.Pattern[str] = re.compile(
            r"(^\s{0,3}(>\s{0,4})?(([`]{3,}(?!`))|[~]{3,}))")
        self.__fenced_code_end_regex: re.Pattern[str] = re.compile(
            r"(^\s{0,3}(>\s{0,4})?([`]{3,}|[~]{3,})$)")

    def detect(self, context: MarkdownDetectorContext) -> bool:
        if self.__is_fenced_block_started:
            # Search for the FencedCode end.
            if self.__fenced_code_end_regex.search(context.line) is not None or context.end_of_file:
                self.count += 1
                self.__is_fenced_block_started = False
                return True
        else:
            self.__is_fenced_block_started = self.__fenced_code_start_regex.search(context.line) is not None

            # Check if FencedCode block is closed by EOF.
            if self.__is_fenced_block_started and context.end_of_file:
                self.count += 1
                return True

        return False

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        # WORDSNET-26236 Increased from Medium to Big.
        return MarkdownFeatureSignificance.Big

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.FencedCode