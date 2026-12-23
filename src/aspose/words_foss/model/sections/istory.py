from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.storytype import StoryType

if TYPE_CHECKING:
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.paragraphcollection import ParagraphCollection
    from aspose.words_foss.model.tables.tablecollection import TableCollection


class IStory(ABC):
    @property
    @abstractmethod
    def first_paragraph(self) -> "Paragraph":
        raise NotImplementedError

    @property
    @abstractmethod
    def last_paragraph(self) -> "Paragraph":
        raise NotImplementedError

    @property
    @abstractmethod
    def paragraphs(self) -> "ParagraphCollection":
        raise NotImplementedError

    @property
    @abstractmethod
    def story_type(self) -> StoryType:
        raise NotImplementedError

    @property
    @abstractmethod
    def tables(self) -> "TableCollection":
        raise NotImplementedError