from __future__ import annotations
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth


class SpanContext:
    def __init__(self) -> None:
        self.__span: int = 0
        self.__span_index: int = 0
        self.__last_column_index: int = 0
        self.__cell_preferred_width: PreferredWidth = None
        self.__all_columns_are_fixed: bool = True
        self.__all_columns_are_percent: bool = True
        self.__has_auto: bool = False
        self.__total_percent: float = 0.0
        self.__total_fixed: float = 0.0
        self.__cell_layout_width: LayoutWidth = None
        self.__span_layout_width: LayoutWidth = None

    @property
    def all_columns_are_fixed(self) -> bool:
        return self.__all_columns_are_fixed

    @all_columns_are_fixed.setter
    def all_columns_are_fixed(self, value: bool) -> None:
        self.__all_columns_are_fixed = value

    @property
    def all_columns_are_percent(self) -> bool:
        return self.__all_columns_are_percent

    @all_columns_are_percent.setter
    def all_columns_are_percent(self, value: bool) -> None:
        self.__all_columns_are_percent = value

    @property
    def cell_layout_width(self) -> LayoutWidth:
        return self.__cell_layout_width

    @cell_layout_width.setter
    def cell_layout_width(self, value: LayoutWidth) -> None:
        self.__cell_layout_width = value

    @property
    def cell_preferred_width(self) -> PreferredWidth:
        return self.__cell_preferred_width

    @cell_preferred_width.setter
    def cell_preferred_width(self, value: PreferredWidth) -> None:
        self.__cell_preferred_width = value

    @property
    def has_auto(self) -> bool:
        return self.__has_auto

    @has_auto.setter
    def has_auto(self, value: bool) -> None:
        self.__has_auto = value

    @property
    def last_column_index(self) -> int:
        return self.__last_column_index

    @last_column_index.setter
    def last_column_index(self, value: int) -> None:
        self.__last_column_index = value

    @property
    def span(self) -> int:
        return self.__span

    @span.setter
    def span(self, value: int) -> None:
        self.__span = value

    @property
    def span_index(self) -> int:
        return self.__span_index

    @span_index.setter
    def span_index(self, value: int) -> None:
        self.__span_index = value

    @property
    def span_layout_width(self) -> LayoutWidth:
        return self.__span_layout_width

    @span_layout_width.setter
    def span_layout_width(self, value: LayoutWidth) -> None:
        self.__span_layout_width = value

    @property
    def total_fixed(self) -> float:
        return self.__total_fixed

    @total_fixed.setter
    def total_fixed(self, value: float) -> None:
        self.__total_fixed = value

    @property
    def total_percent(self) -> float:
        return self.__total_percent

    @total_percent.setter
    def total_percent(self, value: float) -> None:
        self.__total_percent = value