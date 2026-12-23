from __future__ import annotations
from dotnet.drawing import Color
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.iglow import IGlow


class GlowFormat:
    def __init__(self, parent: IGlow) -> None:
        self.__parent: IGlow = parent

    @property
    def color(self) -> Color:
        return self.__parent.color

    @color.setter
    def color(self, value: Color) -> None:
        self.__parent.color = value

    @property
    def radius(self) -> float:
        return self.__parent.radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__parent.radius = value

    def remove(self) -> None:
        self.__parent.remove_glow()

    @property
    def transparency(self) -> float:
        return self.__parent.transparency

    @transparency.setter
    def transparency(self, value: float) -> None:
        self.__parent.transparency = value