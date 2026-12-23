from __future__ import annotations
from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.styles.style import Style


class RefDocTocEntryExtractorOptions(ITocEntryExtractorOptions):
    def __init__(self, options: ITocEntryExtractorOptions) -> None:
        self.__options: ITocEntryExtractorOptions = options

    @property
    def are_custom_styles_specified(self) -> bool:
        return self.__options.are_custom_styles_specified

    @property
    def captionless_table_of_figures_label(self) -> str:
        return self.__options.captionless_table_of_figures_label

    @property
    def end(self) -> FieldEnd:
        return None

    @property
    def entry_type(self) -> int:
        return self.__options.entry_type

    def get_level_for_custom_style(self, paragraph: Paragraph, style: Style) -> int:
        return self.__options.get_level_for_custom_style(paragraph, style)

    def get_range_bookmark(self) -> Bookmark:
        return None

    @property
    def heading_level_range(self) -> LevelRange:
        return self.__options.heading_level_range

    @property
    def include_ref_doc_fields(self) -> bool:
        return False

    @property
    def include_toc_entry_fields(self) -> bool:
        return self.__options.include_toc_entry_fields

    @property
    def is_bookmark_range_specified(self) -> bool:
        return False

    @property
    def is_entry_level_range_specified(self) -> bool:
        return self.__options.is_entry_level_range_specified

    @property
    def is_heading_level_range_specified(self) -> bool:
        return self.__options.is_heading_level_range_specified

    @property
    def is_table_of_figures(self) -> bool:
        return self.__options.is_table_of_figures

    @property
    def skip_tables(self) -> bool:
        return self.__options.skip_tables

    @property
    def start(self) -> FieldStart:
        return None

    @property
    def table_of_figures_label(self) -> str:
        return self.__options.table_of_figures_label

    @property
    def toc_entry_level_range(self) -> LevelRange:
        return self.__options.toc_entry_level_range

    @property
    def use_paragraph_outline_level(self) -> bool:
        return self.__options.use_paragraph_outline_level