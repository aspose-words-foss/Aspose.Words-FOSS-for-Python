from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula


class DmlGuide:
    def __init__(self, name: str, formula: DmlFormula, isPreset: bool) -> None:
        self.__name: str = name
        self.__formula: DmlFormula = formula
        self.__is_preset: bool = isPreset

    def clone(self) -> DmlGuide:
        lhs = copy.copy(self)
        if self.__formula is not None:
            lhs.__formula = self.__formula.clone()
        return lhs

    @property
    def formula(self) -> DmlFormula:
        return self.__formula

    @formula.setter
    def formula(self, value: DmlFormula) -> None:
        self.__formula = value

    @property
    def is_preset(self) -> bool:
        return self.__is_preset

    @is_preset.setter
    def is_preset(self, value: bool) -> None:
        self.__is_preset = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value