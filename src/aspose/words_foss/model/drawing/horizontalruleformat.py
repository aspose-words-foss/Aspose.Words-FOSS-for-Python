from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class HorizontalRuleFormat:
    def __init__(self, shape: Shape) -> None:
        self.__shape: Shape = shape

    @property
    def alignment(self) -> HorizontalRuleAlignment:
        return self.__shape.horizontal_rule.align

    @alignment.setter
    def alignment(self, value: HorizontalRuleAlignment) -> None:
        self.__shape.horizontal_rule.align = value

    @property
    def color(self) -> Color:
        return self.__shape.fill_color

    @color.setter
    def color(self, value: Color) -> None:
        self.__shape.fill_color = value

    @property
    def height(self) -> float:
        return self.__shape.height

    @height.setter
    def height(self, value: float) -> None:
        self.set_height_internal(value)

    @property
    def no_shade(self) -> bool:
        return self.__shape.horizontal_rule.no_shade

    @no_shade.setter
    def no_shade(self, value: bool) -> None:
        self.__shape.horizontal_rule.no_shade = value

    def set_height_internal(self, value: float) -> None:
        value = argumentutil.validate_range(value, 0, 0, 1584, 1584, True, "Height")
        self.__shape.height = value

    def set_width_percent_internal(self, value: float) -> None:
        value = argumentutil.validate_range(value, 1, 1, 100, 100, True, "WidthPercent")
        self.__shape.horizontal_rule.percent = value

    @property
    def width_percent(self) -> float:
        return self.__shape.horizontal_rule.percent

    @width_percent.setter
    def width_percent(self, value: float) -> None:
        self.set_width_percent_internal(value)