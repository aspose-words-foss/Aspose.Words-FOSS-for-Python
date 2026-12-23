from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.celler.cellercell import CellerCell
    from aspose.words_foss.rw.celler.cellerrow import CellerRow
    from aspose.words_foss.model.tables.table import Table


class CellerTable_partial_part_1:
    @property
    def cur_cell(self) -> CellerCell:
        row = self.cur_row
        col_idx = self._CellerTable__cur_col_idx
        if row is not None and col_idx < self.column_count:
            cells = row.cells
            if not 0 <= col_idx < len(cells):
                from dotnet.exceptions import ArgumentOutOfRangeException

                raise ArgumentOutOfRangeException()
            return cells[col_idx]
        return None

    @property
    def cur_row(self) -> CellerRow:
        rows = self._CellerTable__rows
        row_idx = self._CellerTable__cur_row_idx
        if row_idx >= len(rows):
            return None
        if not 0 <= row_idx < len(rows):
            from dotnet.exceptions import ArgumentOutOfRangeException

            raise ArgumentOutOfRangeException()
        return rows[row_idx]

    def get_column_widths(self) -> list[int]:
        result = [0] * (self._CellerTable__column_positions.count - 1)
        for i in range(len(result)):
            result[i] = self.get_column_width(i)
        return result

    def goto_first_cell(self) -> None:
        self._CellerTable__cur_col_idx = -1
        self.goto_next_cell()

    def goto_first_row(self) -> None:
        self._CellerTable__cur_row_idx = 0

    def goto_next_cell(self) -> None:
        if self._CellerTable__goto_merged_cells:
            self._CellerTable__cur_col_idx += 1
        else:
            while True:
                self._CellerTable__cur_col_idx += 1
                cell = self.cur_cell
                if cell is None or not cell.cell_pr.is_merged_to_previous:
                    break

    def goto_next_row(self) -> None:
        self._CellerTable__cur_row_idx += 1

    @property
    def has_pad_cells(self) -> bool:
        return self._CellerTable__has_pad_cells

    @property
    def has_row_without_misaligned_columns(self) -> bool:
        return self._CellerTable__has_row_without_misaligned_columns

    @property
    def table_node(self) -> Table:
        return self._CellerTable__table_node

    @property
    def table_width(self) -> int:
        return self.get_column_width(0, self.column_count)