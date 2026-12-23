from __future__ import annotations

import copy
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier


class DmlChartColorStyleVariation:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, *modifiers: IDmlColorModifier) -> None: ...

    def __init__(self, *modifiers: IDmlColorModifier) -> None:
        self.__color_modifiers: list[IDmlColorModifier] = None
        for modifier in modifiers:
            self.color_modifiers.append(modifier)

    def clone(self) -> DmlChartColorStyleVariation:
        lhs = copy.copy(self)
        if self.__color_modifiers is not None:
            lhs.__color_modifiers = []
            for modifier in self.__color_modifiers:
                lhs.__color_modifiers.append(modifier.clone())
        return lhs

    @property
    def color_modifiers(self) -> list[IDmlColorModifier]:
        if self.__color_modifiers is None:
            self.__color_modifiers = []
        return self.__color_modifiers

    @color_modifiers.setter
    def color_modifiers(self, value: list[IDmlColorModifier]) -> None:
        self.__color_modifiers = value