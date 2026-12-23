from __future__ import annotations
from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.styles.style import Style
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LevelRange = _lazy_import(globals(), 'LevelRange', 'aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange', 'LevelRange')


class TocEntryExtractorOptions(ITocEntryExtractorOptions):
    def __init__(self) -> None:
        self.__skip_tables: bool = False

    @property
    def are_custom_styles_specified(self) -> bool:
        return False

    @property
    def captionless_table_of_figures_label(self) -> str:
        raise InvalidOperationException()

    @property
    def end(self) -> FieldEnd:
        return None

    @property
    def entry_type(self) -> int:
        raise InvalidOperationException()

    def get_level_for_custom_style(self, paragraph: Paragraph, style: Style) -> int:
        raise InvalidOperationException()

    def get_range_bookmark(self) -> Bookmark:
        raise InvalidOperationException()

    @property
    def heading_level_range(self) -> LevelRange:
        return LevelRange.MaxRange

    @property
    def include_ref_doc_fields(self) -> bool:
        return False

    @property
    def include_toc_entry_fields(self) -> bool:
        return False

    @property
    def is_bookmark_range_specified(self) -> bool:
        return False

    @property
    def is_entry_level_range_specified(self) -> bool:
        return False

    @property
    def is_heading_level_range_specified(self) -> bool:
        return False

    @property
    def is_table_of_figures(self) -> bool:
        return False

    @property
    def skip_tables(self) -> bool:
        return self.__skip_tables

    @skip_tables.setter
    def skip_tables(self, value: bool) -> None:
        self.__skip_tables = value

    @property
    def start(self) -> FieldStart:
        return None

    @property
    def table_of_figures_label(self) -> str:
        raise InvalidOperationException()

    @property
    def toc_entry_level_range(self) -> LevelRange:
        raise InvalidOperationException()

    @property
    def use_paragraph_outline_level(self) -> bool:
        return True