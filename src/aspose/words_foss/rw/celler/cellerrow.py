from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.celler.cellercell import CellerCell

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.row import Row


class CellerRow:
    def __init__(self, columnCount: int, rowNode: "Row") -> None:
        self.__cells = [None] * columnCount
        self.__row_node = rowNode
        self.__is_first_in_group = False
        self.__is_heading = False
        self.__is_merged = False
        self.__merged_rows_above = 0
        self.__merged_rows_height = 0.0

    @property
    def cells(self) -> list[CellerCell]:
        return self.__cells

    @property
    def is_first_in_group(self) -> bool:
        return self.__is_first_in_group

    @is_first_in_group.setter
    def is_first_in_group(self, value: bool) -> None:
        self.__is_first_in_group = value

    @property
    def is_heading(self) -> bool:
        return self.__is_heading

    @is_heading.setter
    def is_heading(self, value: bool) -> None:
        self.__is_heading = value

    @property
    def is_merged(self) -> bool:
        return self.__is_merged

    @is_merged.setter
    def is_merged(self, value: bool) -> None:
        self.__is_merged = value

    @property
    def merged_rows_above(self) -> int:
        return self.__merged_rows_above

    @merged_rows_above.setter
    def merged_rows_above(self, value: int) -> None:
        self.__merged_rows_above = value

    @property
    def merged_rows_height(self) -> float:
        return self.__merged_rows_height

    @merged_rows_height.setter
    def merged_rows_height(self, value: float) -> None:
        self.__merged_rows_height = value

    @property
    def row_node(self) -> "Row":
        return self.__row_node