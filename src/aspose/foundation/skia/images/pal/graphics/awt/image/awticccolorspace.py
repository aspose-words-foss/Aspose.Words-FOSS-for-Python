from __future__ import annotations

from typing import overload

from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from dotnet.exceptions import NotImplementedException
else:
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class AwtIccColorSpace(AwtColorSpace):
    @overload
    def __init__(self, type: AwtColorSpaceType, numcomponents: int, /) -> None: ...
    @overload
    def __init__(self, type: AwtColorSpaceType, numcomponents: int, isLinearRGB: bool, /) -> None: ...
    def __init__(self, type: AwtColorSpaceType, numcomponents: int, isLinearRGB: bool = ..., /) -> None:
        if isLinearRGB is ...:
            isLinearRGB = False
        super().__init__(type, numcomponents)
        self.__min_val: list[float] = [0.0] * numcomponents
        self.__max_val: list[float] = [1.0] * numcomponents
        self.__need_scale_init: bool = (type == AwtColorSpaceType.Rgb) or (type == AwtColorSpaceType.Gray)
        self.__linear_rgb: bool = isLinearRGB

    def to_rgb(self, colorvalue: list[float]) -> list[float]:
        raise NotImplementedException()
