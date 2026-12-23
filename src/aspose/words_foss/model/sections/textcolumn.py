from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class TextColumn:
    def __init__(self) -> None:
        self.__width: int = 0
        self.__space_after: int = 0

    def clone(self) -> TextColumn:
        clone = copy.copy(self)
        return clone

    @property
    def has_data(self) -> bool:
        return (self.__width > 0) or (self.__space_after > 0)

    @property
    def raw_space_after(self) -> int:
        return self.__space_after

    @raw_space_after.setter
    def raw_space_after(self, value: int) -> None:
        self.__space_after = value

    @property
    def raw_width(self) -> int:
        return self.__width

    @raw_width.setter
    def raw_width(self, value: int) -> None:
        self.__width = value

    @property
    def space_after(self) -> float:
        return convertutilcore.twip_to_point(self.__space_after)

    @space_after.setter
    def space_after(self, value: float) -> None:
        if 0 > value:
            raise ArgumentOutOfRangeException("value")

        twip_value = convertutilcore.point_to_twip(value)
        self.__space_after = twip_value

    @property
    def width(self) -> float:
        return convertutilcore.twip_to_point(self.__width)

    @width.setter
    def width(self, value: float) -> None:
        if 0 > value:
            raise ArgumentOutOfRangeException("value")

        twip_value = convertutilcore.point_to_twip(value)
        self.__width = twip_value