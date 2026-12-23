from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.ireflection import IReflection


class ReflectionFormat:
    def __init__(self, parent: IReflection) -> None:
        self.__parent: IReflection = parent

    @property
    def blur(self) -> float:
        return self.__parent.blur

    @blur.setter
    def blur(self, value: float) -> None:
        self.__parent.blur = value

    @property
    def distance(self) -> float:
        return self.__parent.distance

    @distance.setter
    def distance(self, value: float) -> None:
        self.__parent.distance = value

    def remove(self) -> None:
        self.__parent.remove_reflection()

    @property
    def size(self) -> float:
        return self.__parent.reflection_size

    @size.setter
    def size(self, value: float) -> None:
        self.__parent.reflection_size = value

    @property
    def transparency(self) -> float:
        return self.__parent.reflection_transparency

    @transparency.setter
    def transparency(self, value: float) -> None:
        self.__parent.reflection_transparency = value