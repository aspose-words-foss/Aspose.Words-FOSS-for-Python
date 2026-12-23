from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.styles.style import Style


class ITocEntryExtractorOptions(ABC):
    @property
    @abstractmethod
    def are_custom_styles_specified(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def captionless_table_of_figures_label(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def end(self) -> FieldEnd:
        raise NotImplementedError

    @property
    @abstractmethod
    def entry_type(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_level_for_custom_style(self, paragraph: Paragraph, style: Style) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_range_bookmark(self) -> Bookmark:
        raise NotImplementedError

    @property
    @abstractmethod
    def heading_level_range(self) -> LevelRange:
        raise NotImplementedError

    @property
    @abstractmethod
    def include_ref_doc_fields(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def include_toc_entry_fields(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_bookmark_range_specified(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_entry_level_range_specified(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_heading_level_range_specified(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_table_of_figures(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def skip_tables(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def start(self) -> FieldStart:
        raise NotImplementedError

    @property
    @abstractmethod
    def table_of_figures_label(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def toc_entry_level_range(self) -> LevelRange:
        raise NotImplementedError

    @property
    @abstractmethod
    def use_paragraph_outline_level(self) -> bool:
        raise NotImplementedError