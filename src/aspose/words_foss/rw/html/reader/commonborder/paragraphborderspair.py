from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.commonborder.bordersinfo import BordersInfo


class ParagraphBordersPair:
    def __init__(self, paragraph: Paragraph, borders: BordersInfo) -> None:

        self.Paragraph: Paragraph = paragraph
        self.Borders: BordersInfo = borders