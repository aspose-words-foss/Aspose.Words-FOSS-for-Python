from __future__ import annotations
from aspose.words_foss.model.sections.orientation import Orientation
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections import orientation as orientation_mod
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
else:
    orientation_mod = _lazy_import(globals(), 'orientation_mod', 'aspose.words_foss.model.sections', 'orientation')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')


class PageProperties:
    def __init__(self) -> None:
        self.__left_margin: int = 0
        self.__right_margin: int = 0
        self.__top_margin: int = 0
        self.__bottom_margin: int = 0
        self.__gutter: int = 0
        self.__is_gutter_at_top_set: bool = False
        self.__is_rtl_gutter: bool = False
        self.__multiple_pages: MultiplePagesType = MultiplePagesType(0)
        self.__orientation: Orientation = orientation_mod.Orientation.Portrait
        self.__orientation_matches_first_section: bool = True
        self.__different_odd_even_page_header: bool = False

    @property
    def bottom_margin(self) -> int:
        return self.__bottom_margin

    @bottom_margin.setter
    def bottom_margin(self, value: int) -> None:
        self.__bottom_margin = value

    @property
    def different_odd_even_page_header(self) -> bool:
        return self.__different_odd_even_page_header

    @different_odd_even_page_header.setter
    def different_odd_even_page_header(self, value: bool) -> None:
        self.__different_odd_even_page_header = value

    @property
    def gutter(self) -> int:
        return self.__gutter

    @gutter.setter
    def gutter(self, value: int) -> None:
        self.__gutter = value

    @property
    def is_gutter_at_top_set(self) -> bool:
        return self.__is_gutter_at_top_set

    @is_gutter_at_top_set.setter
    def is_gutter_at_top_set(self, value: bool) -> None:
        self.__is_gutter_at_top_set = value

    @property
    def is_rtl_gutter(self) -> bool:
        return self.__is_rtl_gutter

    @is_rtl_gutter.setter
    def is_rtl_gutter(self, value: bool) -> None:
        self.__is_rtl_gutter = value

    @property
    def left_margin(self) -> int:
        return self.__left_margin

    @left_margin.setter
    def left_margin(self, value: int) -> None:
        self.__left_margin = value

    @property
    def multiple_pages(self) -> MultiplePagesType:
        return self.__multiple_pages

    @multiple_pages.setter
    def multiple_pages(self, value: MultiplePagesType) -> None:
        self.__multiple_pages = value

    @property
    def orientation(self) -> Orientation:
        return self.__orientation

    @orientation.setter
    def orientation(self, value: Orientation) -> None:
        self.__orientation = value

    @property
    def orientation_matches_first_section(self) -> bool:
        return self.__orientation_matches_first_section

    @orientation_matches_first_section.setter
    def orientation_matches_first_section(self, value: bool) -> None:
        self.__orientation_matches_first_section = value

    @property
    def right_margin(self) -> int:
        return self.__right_margin

    @right_margin.setter
    def right_margin(self, value: int) -> None:
        self.__right_margin = value

    @property
    def top_margin(self) -> int:
        return self.__top_margin

    @top_margin.setter
    def top_margin(self, value: int) -> None:
        self.__top_margin = value