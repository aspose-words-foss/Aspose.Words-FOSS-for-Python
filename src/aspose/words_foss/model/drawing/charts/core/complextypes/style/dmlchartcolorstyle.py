from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation import DmlChartColorStyleVariation
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor


class DmlChartColorStyle(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__colors: list[DmlColor] = None
        self.__variations: list[DmlChartColorStyleVariation] = None
        self.__method: str = None
        self.__id: str = None

    def clone(self) -> DmlChartColorStyle:
        lhs = copy.copy(self)
        if self.__colors is not None:
            lhs.__colors = [color.clone() for color in self.__colors]

        if self.__variations is not None:
            lhs.__variations = [variation.clone() for variation in self.__variations]

        lhs.extensions = self.clone_extensions()

        return lhs

    def get_color(self, index: int) -> DmlColor:

        color_count = len(self.__colors)
        color_index = abs(index) % color_count
        if index < 0:
            color_index = -color_index
        if not 0 <= color_index < color_count:
            raise IndexError("Index was outside the bounds of the array.")
        color = self.__colors[color_index].clone()

        variation_index = abs(index) // color_count
        if index < 0:
            variation_index = -variation_index
        if len(self.__variations) > 0:
            variation_count = len(self.__variations)
            sign = -1 if variation_index < 0 else 1
            variation_index = sign * (abs(variation_index) % variation_count)
            if not 0 <= variation_index < variation_count:
                raise IndexError("Index was outside the bounds of the array.")
            color_modifiers = self.__variations[variation_index].color_modifiers
            if color.color_modifiers is None:
                color.color_modifiers = []
            for color_modifier in color_modifiers:
                color.color_modifiers.append(color_modifier.clone())

        return color

    @property
    def colors(self) -> list[DmlColor]:
        return self.__colors

    @colors.setter
    def colors(self, value: list[DmlColor]) -> None:
        self.__colors = value

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def method(self) -> str:
        return self.__method

    @method.setter
    def method(self, value: str) -> None:
        self.__method = value

    @property
    def variations(self) -> list[DmlChartColorStyleVariation]:
        return self.__variations

    @variations.setter
    def variations(self, value: list[DmlChartColorStyleVariation]) -> None:
        self.__variations = value