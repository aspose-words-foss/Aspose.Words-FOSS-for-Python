from abc import ABC, abstractmethod


class IBidiParagraphLevelOverride(ABC):
    @abstractmethod
    def get_embedding_level(self, previousParagraphs: list["BidiParagraph"], paragraphText: str) -> int:
        raise NotImplementedError