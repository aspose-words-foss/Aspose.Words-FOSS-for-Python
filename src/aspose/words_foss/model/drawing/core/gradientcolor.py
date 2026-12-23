from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')


class GradientColor:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, other: GradientColor, /) -> None: ...

    def __init__(self, other: GradientColor = ..., /) -> None:
        self.Color: DrColor = None
        self.Start: int = 0
        self.__index: int = 0
        if other is ...:
            return
        self.Color = DrColor(other.Color.to_argb())
        self.Start = other.Start

    def equals(self, obj: object) -> bool:
        if obj is None or type(obj) is not GradientColor:
            return False
        other = obj
        return self.Start == other.Start and self.Color.equals(other.Color)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value