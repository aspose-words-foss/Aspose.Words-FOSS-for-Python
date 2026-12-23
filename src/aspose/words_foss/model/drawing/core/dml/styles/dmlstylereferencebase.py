from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor


class DmlStyleReferenceBase:
    def __init__(self) -> None:
        self.__color: DmlColor = None

    def clone(self) -> DmlStyleReferenceBase:
        lhs = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        return lhs

    @property
    def color(self) -> DmlColor:
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @property
    def is_empty(self) -> bool:
        return self.__color is None