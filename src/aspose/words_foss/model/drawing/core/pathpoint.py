from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing import Point
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
else:
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')


class PathPoint:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, x: int, y: int, /) -> None: ...

    @overload
    def __init__(self, point: Point, /) -> None: ...

    @overload
    def __init__(self, x: PathValue, y: PathValue, /) -> None: ...

    def __init__(self, x: int | Point | PathValue = ..., y: int | PathValue = ..., /) -> None:
        if isinstance(x, PathValue):
            value_x, value_y = x, y
        else:
            if x is ...:
                x = Point.empty
            point = x if isinstance(x, Point) else Point(x, y)
            value_x = PathValue(point.x, False)
            value_y = PathValue(point.y, False)
        self.__x: PathValue = value_x
        self.__y: PathValue = value_y

    def to_string(self) -> str:
        return f"X:{self.x.to_string()}, Y:{self.y.to_string()}"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def x(self) -> PathValue:
        return self.__x

    @property
    def y(self) -> PathValue:
        return self.__y