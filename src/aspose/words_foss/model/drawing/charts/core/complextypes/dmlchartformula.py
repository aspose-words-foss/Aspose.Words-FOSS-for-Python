from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection import FormulaDirection
else:
    FormulaDirection = _lazy_import(globals(), 'FormulaDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection', 'FormulaDirection')


class DmlChartFormula:
    def __init__(self) -> None:
        self.__value: str = None
        self.__direction: FormulaDirection = FormulaDirection(0)

    def clone(self) -> DmlChartFormula:
        return copy.copy(self)

    @property
    def direction(self) -> FormulaDirection:
        return self.__direction

    @direction.setter
    def direction(self, value: FormulaDirection) -> None:
        self.__direction = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value