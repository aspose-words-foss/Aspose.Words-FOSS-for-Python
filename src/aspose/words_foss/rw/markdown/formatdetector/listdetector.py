from __future__ import annotations
import re

from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorbase import MarkdownDetectorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance import MarkdownFeatureSignificance
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType
    from aspose.words_foss.rw.markdown.formatdetector.quotedetector import QuoteDetector
else:
    MarkdownDetectorContext = _lazy_import(globals(), 'MarkdownDetectorContext', 'aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext', 'MarkdownDetectorContext')
    MarkdownFeatureSignificance = _lazy_import(globals(), 'MarkdownFeatureSignificance', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance', 'MarkdownFeatureSignificance')
    MarkdownFeatureType = _lazy_import(globals(), 'MarkdownFeatureType', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype', 'MarkdownFeatureType')
    QuoteDetector = _lazy_import(globals(), 'QuoteDetector', 'aspose.words_foss.rw.markdown.formatdetector.quotedetector', 'QuoteDetector')


class ListDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__is_list_started = False
        self.__list_marker = "\x00"
        self.__quote_level = 0
        self.__list_regex = re.compile(
            r"(^(\s{0,3}([>]+\s{0,4})?)?) ((\d+\.|[*+-])$ | (\d+\.|[*+-])\s+)",
            re.VERBOSE,
        )

    def detect(self, context: MarkdownDetectorContext) -> bool:
        if (context.prev_line_detected_features is None) or MarkdownDetectorContext.can_break_paragraph(
            context.prev_line_detected_features
        ):
            self.__is_list_started = False

        match = self.__list_regex.search(context.line)
        if match is not None:
            prev_quote_level = self.__quote_level
            self.__quote_level = QuoteDetector.get_quote_level(match.group(0))

            prev_list_marker = self.__list_marker
            self.__list_marker = ListDetector.get_list_marker(match.group(0))

            # If it is not a continuation of a previous List, then start a new one.
            if not self.__is_list_started:
                self.count += 1
                self.__is_list_started = True
                return True

            # If previous and current Lists are inside Quotes of different levels,
            # then we need to start a new List.
            if prev_quote_level != self.__quote_level:
                self.count += 1
                return True

            # Changing the bullet or ordered list marker starts a new list.
            if prev_list_marker != self.__list_marker:
                self.count += 1
                return True

        return False

    @staticmethod
    def get_list_marker(list: str) -> str:

        marker_idx = -1
        for i, ch in enumerate(list):
            if ch in ("*", "-", "+"):
                marker_idx = i
                break

        # If none of markers for unordered lists were found, then we have an ordered list that starts from a digit.
        if marker_idx == -1:
            return "1"

        return list[marker_idx]

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Medium

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.List