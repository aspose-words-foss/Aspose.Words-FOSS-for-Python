from __future__ import annotations

from aspose.words_foss.model.tables.cell import Cell
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.references.cellenumerationdirection import CellEnumerationDirection
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.expressions.references.onedimensioncellrange import OneDimensionCellRange
else:
    CellEnumerationDirection = _lazy_import(globals(), 'CellEnumerationDirection', 'aspose.words_foss.model.fields.expressions.references.cellenumerationdirection', 'CellEnumerationDirection')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class OneDimensionCellRangeEnumerator:
    def __init__(self, range: OneDimensionCellRange) -> None:
        self._range: OneDimensionCellRange = range
        self._current_position: CellPosition = self._range.reference_position.clone()
        self.__current = None

    @staticmethod
    def create_instance(range: OneDimensionCellRange) -> OneDimensionCellRangeEnumerator:
        from aspose.words_foss.model.fields.expressions.references.updowncellrangeenumerator import UpDownCellRangeEnumerator
        from aspose.words_foss.model.fields.expressions.references.rightleftcellrangeenumerator import RightLeftCellRangeEnumerator

        instance = None
        direction = range.direction
        if direction == CellEnumerationDirection.Up or direction == CellEnumerationDirection.Down:
            instance = UpDownCellRangeEnumerator(range)
        elif direction == CellEnumerationDirection.Left or direction == CellEnumerationDirection.Right:
            instance = RightLeftCellRangeEnumerator(range)
        else:
            OneDimensionCellRangeEnumerator.throw_on_invalid_direction()
        return instance

    @property
    def current(self) -> Cell | object:
        return self.__current

    @current.setter
    def current(self, value: Cell | object) -> None:
        self.__current = value

    def dispose(self) -> None:
        # Nothing to dispose.
        pass

    @staticmethod
    def is_cell_merged(cell: Cell) -> bool:
        return (cell.cell_pr.vertical_merge == CellMerge.Previous) or (
            cell.cell_pr.horizontal_merge == CellMerge.Previous
        )

    def move_next(self) -> bool:
        # WORDSNET-25839 Ignore merged cells.
        while True:
            is_move_successful = self.move_to_next_cell()

            self.current = self._current_position.cell if is_move_successful else None

            # WORDSNET-25839 Ignore merged cells. Move on if the cell is merged.
            if not (is_move_successful and self.is_cell_merged(self.current)):
                break

        return is_move_successful

    def move_to_next_cell(self) -> bool:
        raise NotImplementedError

    def reset(self) -> None:
        self._current_position = self._range.reference_position.clone()
        self.current = None

    @staticmethod
    def throw_on_invalid_direction() -> None:
        raise InvalidOperationException("Unknown cell enumeration direction.")

    def __iter__(self) -> OneDimensionCellRangeEnumerator:
        return self

    def __next__(self) -> Cell | object:
        if self.move_next():
            return self.current
        raise StopIteration

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
