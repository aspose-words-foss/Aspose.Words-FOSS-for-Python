from __future__ import annotations

import copy
import re
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.numbering import numberconverter
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    numberconverter = _lazy_import(globals(), 'numberconverter', 'aspose.words_foss.model.numbering', 'numberconverter')

if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.tables.table import Table


class CellPosition:
    __cell_position_a_1_notation_regex: re.Pattern[str] = re.compile(
        r"^([A-Z]{1,2})?(\d{1,5})?$", re.IGNORECASE)
    __cell_position_r_1_c_1_notation_regex: re.Pattern[str] = re.compile(
        r"^R(\d{1,5})C(\d{1,5})$", re.IGNORECASE)
    __invalid_column_name: str = "!Invalid column name."

    @overload
    def __init__(self, cell: Cell, /) -> None: ...
    @overload
    def __init__(self, table: Table, columnIndex: int, rowIndex: int, /) -> None: ...
    def __init__(self, cell: Cell | Table, columnIndex: int = ..., rowIndex: int = ..., /) -> None:
        if columnIndex is ...:
            table = cell.parent_table
            column_index = cell.column_index
            row_index = cell.row_index
        else:
            table = cell
            column_index = columnIndex
            row_index = rowIndex
        self.__table = table
        self.__column_index = column_index
        self.__row_index = row_index

    @staticmethod
    def are_same(position1: CellPosition, position2: CellPosition) -> bool:
        return (position1.column_index == position2.column_index) and (position1.row_index == position2.row_index)

    @property
    def cell(self) -> Cell:
        return self.__table.get_cell(self.column_index, self.row_index)

    def clone(self) -> CellPosition:
        return copy.copy(self)

    @property
    def column_index(self) -> int:
        return self.__column_index

    @column_index.setter
    def column_index(self, value: int) -> None:
        self.__column_index = value

    @property
    def is_at_first_column(self) -> bool:
        return self.column_index == 0

    @property
    def is_at_first_row(self) -> bool:
        return self.row_index == 0

    @property
    def is_at_last_column(self) -> bool:
        return self.column_index == self.__table.rows[self.row_index].cells.count - 1

    @property
    def is_at_last_row(self) -> bool:
        return self.row_index == self.__table.rows.count - 1

    def is_column_valid(self, rowIndex: int, columnIndex: int) -> bool:
        return (self.is_row_valid(rowIndex)
                and (0 <= columnIndex)
                and (columnIndex < self.__table.rows[rowIndex].cells.count))

    def is_row_valid(self, rowIndex: int) -> bool:
        return (0 <= rowIndex) and (rowIndex < self.__table.rows.count)

    @property
    def is_valid(self) -> bool:
        return self.is_column_valid(self.row_index, self.column_index)

    def move_down(self, step: int) -> bool:
        # WORDSNET-6456 Since the column index might be negative after parsing an invalid
        # column name, any operation with an invalid cell position is prohibited.
        if self.column_index < 0:
            return False

        new_row_index = self.row_index + step
        is_new_index_valid = self.is_row_valid(new_row_index)
        if is_new_index_valid:
            self.row_index = new_row_index
        return is_new_index_valid

    def move_right(self, step: int) -> bool:
        # WORDSNET-6456 Because the column index might be negative after parsing an invalid
        # column name, it is checked before use.
        if self.column_index < 0:
            return False

        new_column_index = self.column_index + step
        is_new_index_valid = self.is_column_valid(self.row_index, new_column_index)
        if is_new_index_valid:
            self.column_index = new_column_index
        return is_new_index_valid

    @property
    def row_index(self) -> int:
        return self.__row_index

    @row_index.setter
    def row_index(self, value: int) -> None:
        self.__row_index = value

    def to_string(self) -> str:
        column_name = numberconverter.to_excel_column_name(self.column_index)
        if column_name is None:
            column_name = CellPosition.__invalid_column_name
        return f"{column_name}{self.row_index + 1}"

    def __str__(self) -> str:
        return self.to_string()

    @staticmethod
    def try_parse(table: Table, name: str, cellIndex: int) -> CellPosition:
        result = CellPosition.try_parse_a_1_notation(table, name, cellIndex)
        if result is None:
            result = CellPosition.try_parse_r_1_c_1_notation(table, name)
        return result

    @staticmethod
    def try_parse_a_1_notation(table: Table, name: str, cellIndex: int) -> CellPosition:
        match = CellPosition.__cell_position_a_1_notation_regex.match(name)

        if match is None:
            return None

        start_group = match.group(1)
        end_group = match.group(2)


        if (start_group is not None) and (end_group is not None):
            # One cell.
            # WORDSNET-9786 The row index may exceed the int range; then no position is made.
            row_index = formatterpal.parse_nullable_int(end_group)
            if not row_index.has_value:
                return None
            return CellPosition(table, numberconverter.parse_excel_column_name(start_group), row_index.value - 1)
        elif start_group is not None:
            # One column.
            return CellPosition(table, numberconverter.parse_excel_column_name(start_group), cellIndex)
        else:
            # One row.
            row_index = formatterpal.parse_nullable_int(end_group)
            if not row_index.has_value:
                return None
            return CellPosition(table, cellIndex, row_index.value - 1)

    @staticmethod
    def try_parse_r_1_c_1_notation(table: Table, name: str) -> CellPosition:
        match = CellPosition.__cell_position_r_1_c_1_notation_regex.match(name)

        if match is None:
            return None

        row_group = match.group(1)
        column_group = match.group(2)

        row_value = formatterpal.parse_nullable_int(row_group)
        column_value = formatterpal.parse_nullable_int(column_group)

        if (not row_value.has_value) or (not column_value.has_value):
            return None

        if (row_value.value == 0) or (column_value.value == 0):
            return None

        return CellPosition(table, column_value.value - 1, row_value.value - 1)