from __future__ import annotations
from collections.abc import Iterator

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.fields.expressions.references.icellrange import ICellRange
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.expressions.references.cellenumerationdirection import CellEnumerationDirection
    from aspose.words_foss.model.fields.expressions.references.cellenumerationorientation import CellEnumerationOrientation
    from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.expressions.constants.errorconstant import ErrorConstant
    from aspose.words_foss.model.fields.expressions.fieldcontext import FieldContext
    from aspose.words_foss.model.fields.expressions.constants.nullconstant import NullConstant
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    CellEnumerationDirection = _lazy_import(globals(), 'CellEnumerationDirection', 'aspose.words_foss.model.fields.expressions.references.cellenumerationdirection', 'CellEnumerationDirection')
    CellEnumerationOrientation = _lazy_import(globals(), 'CellEnumerationOrientation', 'aspose.words_foss.model.fields.expressions.references.cellenumerationorientation', 'CellEnumerationOrientation')
    CellPosition = _lazy_import(globals(), 'CellPosition', 'aspose.words_foss.model.fields.expressions.references.cellposition', 'CellPosition')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    ErrorConstant = _lazy_import(globals(), 'ErrorConstant', 'aspose.words_foss.model.fields.expressions.constants.errorconstant', 'ErrorConstant')
    NullConstant = _lazy_import(globals(), 'NullConstant', 'aspose.words_foss.model.fields.expressions.constants.nullconstant', 'NullConstant')


class OneDimensionCellRange(ICellRange):
    def __init__(self, referencePosition: CellPosition, direction: CellEnumerationDirection) -> None:
        self.__reference_position = referencePosition
        self.__direction = direction

    @property
    def always_evaluate_cell_text(self) -> bool:
        return False

    @property
    def direction(self) -> CellEnumerationDirection:
        return self.__direction

    @property
    def empty_cell_value(self) -> Constant:
        orientation = self.orientation
        if orientation == CellEnumerationOrientation.Horizontal:
            return NullConstant.Instance
        if orientation == CellEnumerationOrientation.Vertical:
            return DoubleConstant(0.0)
        raise ArgumentOutOfRangeException()

    @property
    def end(self) -> CellPosition:
        return None

    def get_enumerator(self) -> Iterator[Cell]:
        from aspose.words_foss.model.fields.expressions.references.onedimensioncellrangeenumerator import OneDimensionCellRangeEnumerator

        return OneDimensionCellRangeEnumerator.create_instance(self)

    def __iter__(self) -> Iterator[Cell]:
        return iter(self.get_enumerator())

    @property
    def is_one_cell(self) -> bool:
        return False

    @property
    def is_rectangular(self) -> bool:
        return False

    @property
    def orientation(self) -> CellEnumerationOrientation:
        direction = self.direction
        if direction in (CellEnumerationDirection.Up, CellEnumerationDirection.Down):
            return CellEnumerationOrientation.Vertical
        if direction in (CellEnumerationDirection.Left, CellEnumerationDirection.Right):
            return CellEnumerationOrientation.Horizontal
        raise ArgumentOutOfRangeException()

    @property
    def reference_position(self) -> CellPosition:
        return self.__reference_position

    @property
    def start(self) -> CellPosition:
        return None

    @staticmethod
    def try_parse(context: FieldContext, name: str) -> tuple[Constant, ICellRange]:
        cell_range = None

        upper = name.upper()
        # Word reacts on these words regardless of the culture set.
        # English
        # German ("\u00dcBER" is "ÜBER")
        # Spanish
        if upper in ("ABOVE", "\u00dcBER", "ENCIMA"):
            direction = CellEnumerationDirection.Up
        elif upper in ("LEFT", "LINKS", "IZQUIERDA"):
            direction = CellEnumerationDirection.Left
        elif upper in ("BELOW", "UNTER", "DEBAJO"):
            direction = CellEnumerationDirection.Down
        elif upper in ("RIGHT", "RECHTS", "DERECHA"):
            direction = CellEnumerationDirection.Right
        else:
            # Failed to parse.
            return None, None

        if context.parent_cell is None:
            return ErrorConstant("!The Formula Not In Table"), None

        reference_position = CellPosition(context.parent_cell)

        if direction == CellEnumerationDirection.Up:
            if reference_position.is_at_first_row:
                return ErrorConstant("!Table Index Cannot be Zero"), None
        elif direction == CellEnumerationDirection.Down:
            if reference_position.is_at_last_row:
                return DoubleConstant(0.0), None
        elif direction == CellEnumerationDirection.Left:
            if reference_position.is_at_first_column:
                return ErrorConstant("!Table Index Cannot be Zero"), None
        elif direction == CellEnumerationDirection.Right:
            if reference_position.is_at_last_column:
                return DoubleConstant(0.0), None
        else:
            raise ArgumentOutOfRangeException()

        cell_range = OneDimensionCellRange(reference_position, direction)
        return None, cell_range