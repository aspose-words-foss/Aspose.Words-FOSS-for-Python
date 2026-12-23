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


class HorizontalRuleDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__horizontal_rule_regex = re.compile(
            r"^[ ]{0,3}([-*_])(?:[ ]{0,2}\1){2,}[ ]*$",
            re.MULTILINE,
        )

    def detect(self, context: MarkdownDetectorContext) -> bool:
        # There cannot be a HorizontalRule inside a Heading.
        if context.cur_line_detected_features.contains(MarkdownFeatureType.Heading):
            return False

        if self.__horizontal_rule_regex.search(context.line) is not None:
            self.count += 1
            return True

        return False

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Medium

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.HorizontalRule