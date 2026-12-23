from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance import MarkdownFeatureSignificance
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType


class MarkdownDetectorBase:
    def __init__(self) -> None:
        self.__count: int = 0

    @property
    def count(self) -> int:
        return self.__count

    @count.setter
    def count(self, value: int) -> None:
        self.__count = value

    def detect(self, context: MarkdownDetectorContext) -> bool:
        raise NotImplementedError

    def detect_and_update_context(self, context: MarkdownDetectorContext) -> bool:
        # Reset the number of detected markdown features to zero.
        self.__count = 0

        if self.detect(context):
            context.cur_line_detected_features.add(self.type_)
            return True

        return False

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        raise NotImplementedError

    @property
    def type_(self) -> MarkdownFeatureType:
        raise NotImplementedError

    @property
    def weight(self) -> int:
        return self.__count * int(self.significance)