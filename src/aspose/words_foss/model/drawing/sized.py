from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


class SizeD:
    @overload
    def __init__(self, width: float, height: float, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, width: float = ..., height: float = ..., /) -> None:
        self.__width: float = 0.0 if width is ... else width
        self.__height: float = 0.0 if height is ... else height

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = value

    @property
    def is_empty(self) -> bool:
        return mathutil.is_zero(self.__width) and mathutil.is_zero(self.__height)

    def is_exceeds(self, size: SizeD) -> bool:
        return (self.__width > size.width) or (self.__height > size.height)

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value