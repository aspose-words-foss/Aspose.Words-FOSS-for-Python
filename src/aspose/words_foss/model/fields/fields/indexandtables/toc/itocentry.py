from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange

if TYPE_CHECKING:
    from aspose.words_foss.model.text.paragraph import Paragraph


class ITocEntry(ABC):
    @abstractmethod
    def get_document_outline_title(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_label_range(self) -> NodeRange:
        raise NotImplementedError

    @abstractmethod
    def get_page_number(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_sequence_value(self, sequenceIdentifier: str) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def has_bookmark(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def insert_bookmark(self, bookmarkName: str) -> NodeRange:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_in_field_code(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_linked_style_toc_entry(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def level(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def omit_page_number(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def paragraph(self) -> "Paragraph":
        raise NotImplementedError