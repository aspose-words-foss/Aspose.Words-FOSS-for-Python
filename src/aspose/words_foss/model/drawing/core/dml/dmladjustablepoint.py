from __future__ import annotations

import copy
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustablecoordinate import DmlAdjustableCoordinate
else:
    DmlAdjustableCoordinate = _lazy_import(globals(), 'DmlAdjustableCoordinate', 'aspose.words_foss.model.drawing.core.dml.path.dmladjustablecoordinate', 'DmlAdjustableCoordinate')


class DmlAdjustablePoint:
    @overload
    def __init__(self, x: str, y: str, /) -> None: ...
    @overload
    def __init__(self, x: float, y: float, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, x: str | float = ..., y: str | float = ..., /) -> None:
        if x is ...:
            self.__x = DmlAdjustableCoordinate(0.0)
            self.__y = DmlAdjustableCoordinate(0.0)
        else:
            self.__x = DmlAdjustableCoordinate(x)
            self.__y = DmlAdjustableCoordinate(y)

    def clone(self) -> DmlAdjustablePoint:
        lhs = copy.copy(self)
        lhs.__x = self.__x.clone()
        lhs.__y = self.__y.clone()
        return lhs

    @property
    def x(self) -> DmlAdjustableCoordinate:
        return self.__x

    @x.setter
    def x(self, value: DmlAdjustableCoordinate) -> None:
        self.__x = value if value is not None else DmlAdjustableCoordinate(0.0)

    @property
    def y(self) -> DmlAdjustableCoordinate:
        return self.__y

    @y.setter
    def y(self, value: DmlAdjustableCoordinate) -> None:
        self.__y = value if value is not None else DmlAdjustableCoordinate(0.0)