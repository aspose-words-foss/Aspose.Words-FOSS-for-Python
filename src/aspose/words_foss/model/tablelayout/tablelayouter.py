from __future__ import annotations
from typing import overload

from aspose.foundation.base import convertutilcore
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.tablelayout import extensions
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.tablelayout.tablelayouter_partial_part_1 import TableLayouter_partial_part_1
from aspose.words_foss.model.tablelayout.tablelayouter_partial_part_2 import TableLayouter_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tablelayout.column import Column
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tablelayout.layoutwidth import LayoutWidth
    from aspose.words_foss.model.tablelayout.paragraphmeasurer import ParagraphMeasurer
    from aspose.words_foss.model.tablelayout.spancell import SpanCell
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class TableLayouter(TableLayouter_partial_part_1, TableLayouter_partial_part_2):
    __max_table_width: float = convertutilcore.MaxSizePoint  # 55.87 cm.

    @overload
    def __init__(self, table: Table, /) -> None: ...
    @overload
    def __init__(self, table: Table, suppressNestedTablesUpdates: bool, /) -> None: ...
    def __init__(self, table: Table, suppressNestedTablesUpdates: bool = ..., /) -> None:
        self.__fixed_contributor: Cell = None
        self.__max_contributor: Cell = None
        self.__has_percent: bool = False
        self.__span_max_width: float = 0.0
        self.__columns: list[Column] = None
        self.__are_layout_widths_dirty: bool = True
        self.__table_container_width: float = 0.0
        self.__table_specified_width: float = 0.0
        self.__table_layout_width: LayoutWidth = None
        self.__paragraph_measurer: ParagraphMeasurer = None
        self.__span_cells: list[SpanCell] = None
        self.__available_width: float = 0.0
        self.__auto_count: int = 0
        self.__fixed_count: int = 0
        self.__percent_count: int = 0
        self.__total_auto_min: float = 0.0
        self.__total_auto_max: float = 0.0
        self.__total_fixed_max: float = 0.0
        self.__total_percent: float = 0.0
        self.__margins_width: float = 0.0
        self.__nested_tables: list[Table] = None
        if table.parent_node is None:
            raise InvalidOperationException("The table must be in the document tree before it can be updated.")
        self.__table: Table = table
        self.__suppress_nested_tables_updates: bool = (
            False if suppressNestedTablesUpdates is ... else suppressNestedTablesUpdates
        )

    @staticmethod
    def get_cell_using_grid_spans(table: Table, columnIndex: int, rowIndex: int) -> Cell:
        if (rowIndex < 0) or (rowIndex >= table.rows.count):
            return None

        if columnIndex < 0:
            return None

        cells = table.rows[rowIndex].cells

        # DM It seems, grid before is not taken into account.
        # Let it be for now, the method is used by the "old layouter" only.
        cell_column = 0
        cell_at_index = None
        for cell in cells:
            if cell_column == columnIndex:
                # Cell found.
                cell_at_index = cell
                break
            elif cell_column < columnIndex:
                # Next cell column:
                cell_column += cell.cell_pr.grid_span
            else:
                # Column index does not match a cell start in the given row.
                # This is normal when cells spanning several columns are present, this method just returns null in this case.
                break

        return cell_at_index

    def get_cell_width(self, cell: Cell, columnIndex: int) -> float:
        merge = cell.cell_format.horizontal_merge
        if merge in (CellMerge.None_, CellMerge.First):
            grid_span = extensions.get_horizontal_merge_span(cell)
            return self.get_grid_range_width(columnIndex, grid_span)
        elif merge == CellMerge.Previous:
            return 0.0
        else:
            raise InvalidOperationException("Unknown cell merge.")

    def get_grid_range_width(self, firstColumn: int, columnCount: int) -> float:
        range_start = max(firstColumn, 0)
        range_end = min(range_start + columnCount, len(self.__columns))

        width = 0.0
        for column in range(range_start, range_end):
            width += self.__columns[column].calculated_width

        return width

    def set_cell_widths(self) -> None:
        for row_index in range(self.__table.rows.count):
            for column_index in range(len(self.__columns)):
                cell = self.get_cell_using_grid_spans(self.__table, column_index, row_index)

                # Skip grid columns in the middle of the cell.
                if cell is None:
                    continue

                width = self.get_cell_width(cell, column_index)
                width = min(width, self.__max_table_width)

                # Do not use CellFormat.Width, it sets the preferred width as well.
                cell.cell_pr.width = convertutilcore.point_to_twip(width)