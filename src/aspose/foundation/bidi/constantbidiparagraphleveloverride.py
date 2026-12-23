from __future__ import annotations
from aspose.foundation.bidi.ibidiparagraphleveloverride import IBidiParagraphLevelOverride
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidiparagraph import BidiParagraph


class ConstantBidiParagraphLevelOverride(IBidiParagraphLevelOverride):
    __ltr_instance: IBidiParagraphLevelOverride
    __rtl_instance: IBidiParagraphLevelOverride

    def __init__(self, embeddingLevel: int) -> None:
        self.__embedding_level: int = embeddingLevel

    def get_embedding_level(self, previousParagraphs: list[BidiParagraph], paragraphText: str) -> int:
        return self.__embedding_level

    @staticmethod
    def get_instance(isRtlEmbedding: bool) -> IBidiParagraphLevelOverride:
        return (ConstantBidiParagraphLevelOverride.__rtl_instance
                if isRtlEmbedding
                else ConstantBidiParagraphLevelOverride.__ltr_instance)

    @classmethod
    def _static_init(cls) -> None:
        ConstantBidiParagraphLevelOverride.__ltr_instance = ConstantBidiParagraphLevelOverride(0)
        ConstantBidiParagraphLevelOverride.__rtl_instance = ConstantBidiParagraphLevelOverride(1)


ConstantBidiParagraphLevelOverride._static_init()