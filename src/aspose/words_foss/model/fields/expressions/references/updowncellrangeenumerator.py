from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.fields.expressions.references.onedimensioncellrangeenumerator import OneDimensionCellRangeEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.references.cellenumerationdirection import CellEnumerationDirection
    from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition
    from aspose.words_foss.model.fields.expressions.references.onedimensioncellrange import OneDimensionCellRange
else:
    CellEnumerationDirection = _lazy_import(globals(), 'CellEnumerationDirection', 'aspose.words_foss.model.fields.expressions.references.cellenumerationdirection', 'CellEnumerationDirection')
    CellPosition = _lazy_import(globals(), 'CellPosition', 'aspose.words_foss.model.fields.expressions.references.cellposition', 'CellPosition')


class UpDownCellRangeEnumerator(OneDimensionCellRangeEnumerator):
    __epsilon: float = 1e-13

    def __init__(self, range: OneDimensionCellRange) -> None:
        super().__init__(range)
        step_up = -1
        step_down = 1

        self.__step: int = 0
        self.__force_end_of_range: bool = False

        direction = range.direction
        if direction == CellEnumerationDirection.Up:
            self.__step = step_up
        elif direction == CellEnumerationDirection.Down:
            self.__step = step_down
        else:
            self.throw_on_invalid_direction()

        self.__reference_cell_right_end: float = self.calculate_cell_write_end(
            self._current_position.cell
        )

    @staticmethod
    def calculate_cell_write_end(cell: Cell) -> float:
        right_margin_position = 0.0
        parent_row = cell.parent_row
        for cell_column_index in range(0, cell.column_index + 1):
            right_margin_position += parent_row.cells[cell_column_index].cell_format.width
        return right_margin_position

    def move_to_cell_on_the_refernced_column(self) -> bool:
        # Get the cells in the current row.
        row_cells = (
            self._range.reference_position.cell.parent_table.rows[
                self._current_position.row_index
            ].cells
        )

        # Get the first cell that ends as the reference cell, or righter.
        row_cell_start = 0.0
        cell_column_index = 0
        is_valid_cell_found = False
        while cell_column_index < row_cells.count:
            # The right end of the current cell.
            row_cell_end = row_cell_start + row_cells[cell_column_index].cell_format.width

            # WORDSNET-14013 Compare double values with small epsilon because of precision error.
            is_valid_cell_found = (
                row_cell_end >= self.__reference_cell_right_end - self.__epsilon
            )
            if is_valid_cell_found:
                break
            else:
                # Move to the next cell.
                row_cell_start = row_cell_end
                cell_column_index += 1

        # If the table is jagged, cell above/below may not be found in the given row.
        if is_valid_cell_found:
            self._current_position = CellPosition(row_cells[cell_column_index])
        return is_valid_cell_found

    def move_to_next_cell(self) -> bool:
        if self.__force_end_of_range:
            return False

        # Move to the next row.
        is_move_successful = self._current_position.move_down(self.__step)
        if is_move_successful:
            # Move to the cell which Word considers to be on the same "column" with the referenced cell.
            # If there is no such cell, the range is over.
            is_move_successful = self.move_to_cell_on_the_refernced_column()

            if not is_move_successful:
                # However, if the row is right above/below the referenced row...
                is_next_to_the_reference_row = (
                    abs(self._current_position.row_index - self._range.reference_position.row_index)
                    == 1
                )
                if is_next_to_the_reference_row:
                    # ... use the cell with the same column index regardless of the width.
                    # This is kind of weird, but Word behaves this way.
                    self._current_position.column_index = 0
                    is_move_successful = self._current_position.move_right(
                        self._range.reference_position.column_index
                    )

                    # The next move should fail unconditionally.
                    self.__force_end_of_range = True

        return is_move_successful


UpDownCellRangeEnumerator._static_init = None