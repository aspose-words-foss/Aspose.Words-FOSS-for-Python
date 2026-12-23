from __future__ import annotations
from aspose.words_foss.model.fields.expressions.references.onedimensioncellrangeenumerator import OneDimensionCellRangeEnumerator
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.references.cellenumerationdirection import CellEnumerationDirection
    from aspose.words_foss.model.fields.expressions.references.onedimensioncellrange import OneDimensionCellRange
else:
    CellEnumerationDirection = _lazy_import(globals(), 'CellEnumerationDirection', 'aspose.words_foss.model.fields.expressions.references.cellenumerationdirection', 'CellEnumerationDirection')


class RightLeftCellRangeEnumerator(OneDimensionCellRangeEnumerator):
    def __init__(self, range: OneDimensionCellRange) -> None:
        super().__init__(range)
        self.__step: int
        step_left = -1
        step_right = 1
        direction = range.direction
        if direction == CellEnumerationDirection.Left:
            self.__step = step_left
        elif direction == CellEnumerationDirection.Right:
            self.__step = step_right
        else:
            OneDimensionCellRangeEnumerator.throw_on_invalid_direction()

    def move_to_next_cell(self) -> bool:
        return self._current_position.move_right(self.__step)