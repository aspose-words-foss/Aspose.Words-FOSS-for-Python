from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.bookmarksoutlinelevelcollection import BookmarksOutlineLevelCollection
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    BookmarksOutlineLevelCollection = _lazy_import(globals(), 'BookmarksOutlineLevelCollection', 'aspose.words_foss.model.saving.bookmarksoutlinelevelcollection', 'BookmarksOutlineLevelCollection')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class OutlineOptions:
    def __init__(self) -> None:
        self.__headings_outline_levels: int = 0
        self.__expanded_outline_levels: int = 0
        self.__default_bookmarks_outline_level: int = 0
        self.__bookmarks_outline_levels: BookmarksOutlineLevelCollection = BookmarksOutlineLevelCollection()
        self.__create_missing_outline_levels: bool = False
        self.__create_heading_outlines_from_tables: bool = False

    @property
    def bookmarks_outline_levels(self) -> BookmarksOutlineLevelCollection:
        return self.__bookmarks_outline_levels

    @property
    def create_missing_outline_levels(self) -> bool:
        return self.__create_missing_outline_levels

    @create_missing_outline_levels.setter
    def create_missing_outline_levels(self, value: bool) -> None:
        self.__create_missing_outline_levels = value

    @property
    def create_outlines_for_headings_in_tables(self) -> bool:
        return self.__create_heading_outlines_from_tables

    @create_outlines_for_headings_in_tables.setter
    def create_outlines_for_headings_in_tables(self, value: bool) -> None:
        self.__create_heading_outlines_from_tables = value

    @property
    def default_bookmarks_outline_level(self) -> int:
        return self.__default_bookmarks_outline_level

    @default_bookmarks_outline_level.setter
    def default_bookmarks_outline_level(self, value: int) -> None:
        if (value < 0) or (value > 9):
            raise ArgumentOutOfRangeException("value")
        self.__default_bookmarks_outline_level = value

    @property
    def expanded_outline_levels(self) -> int:
        return self.__expanded_outline_levels

    @expanded_outline_levels.setter
    def expanded_outline_levels(self, value: int) -> None:
        if (value < 0) or (value > 9):
            raise ArgumentOutOfRangeException("value")
        self.__expanded_outline_levels = value

    @property
    def headings_outline_levels(self) -> int:
        return self.__headings_outline_levels

    @headings_outline_levels.setter
    def headings_outline_levels(self, value: int) -> None:
        if (value < 0) or (value > 9):
            raise ArgumentOutOfRangeException("value")
        self.__headings_outline_levels = value