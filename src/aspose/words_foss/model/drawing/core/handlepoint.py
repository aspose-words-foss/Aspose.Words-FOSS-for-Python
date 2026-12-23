from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.handlepositionvalue import HandlePositionValue


class HandlePoint:
    def __init__(self, x: HandlePositionValue, y: HandlePositionValue) -> None:
        self.__x: HandlePositionValue = x
        self.__y: HandlePositionValue = y

    def to_string(self) -> str:
        return f"X:{str(self.x)}, Y:{str(self.y)}"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def x(self) -> HandlePositionValue:
        return self.__x

    @x.setter
    def x(self, value: HandlePositionValue) -> None:
        self.__x = value

    @property
    def y(self) -> HandlePositionValue:
        return self.__y

    @y.setter
    def y(self, value: HandlePositionValue) -> None:
        self.__y = value