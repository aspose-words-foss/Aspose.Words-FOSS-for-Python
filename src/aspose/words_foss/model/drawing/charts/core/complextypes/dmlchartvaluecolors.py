from __future__ import annotations

import copy

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor


class DmlChartValueColors:
    def __init__(self) -> None:
        self.__minimum_color = None
        self.__middle_color = None
        self.__maximum_color = None

    def clone(self) -> DmlChartValueColors:
        lhs = copy.copy(self)
        if self.__minimum_color is not None:
            lhs.__minimum_color = self.__minimum_color.clone()
        if self.__middle_color is not None:
            lhs.__middle_color = self.__middle_color.clone()
        if self.__maximum_color is not None:
            lhs.__maximum_color = self.__maximum_color.clone()
        return lhs

    @property
    def is_empty(self) -> bool:
        return (self.__minimum_color is None) and (self.__middle_color is None) and (self.__maximum_color is None)

    @property
    def maximum_color(self) -> DmlColor:
        return self.__maximum_color

    @maximum_color.setter
    def maximum_color(self, value: DmlColor) -> None:
        self.__maximum_color = value

    @property
    def middle_color(self) -> DmlColor:
        return self.__middle_color

    @middle_color.setter
    def middle_color(self, value: DmlColor) -> None:
        self.__middle_color = value

    @property
    def minimum_color(self) -> DmlColor:
        return self.__minimum_color

    @minimum_color.setter
    def minimum_color(self, value: DmlColor) -> None:
        self.__minimum_color = value