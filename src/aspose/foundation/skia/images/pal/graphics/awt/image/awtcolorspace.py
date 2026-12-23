from __future__ import annotations

import threading

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces import AwtColorSpaces
    from dotnet.exceptions import ArgumentException
else:
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    AwtColorSpaces = _lazy_import(globals(), 'AwtColorSpaces', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces', 'AwtColorSpaces')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class AwtColorSpace:
    __s_rgb_space: AwtColorSpace = None
    __gray_space: AwtColorSpace = None
    __linear_rgb_space: AwtColorSpace = None
    __locker: threading.RLock = threading.RLock()

    def __init__(self, type: AwtColorSpaceType, numcomponents: int) -> None:
        self.__type: AwtColorSpaceType = type
        self.__num_components: int = numcomponents

    @staticmethod
    def get_instance(colorspace: AwtColorSpaces) -> AwtColorSpace:
        from aspose.foundation.skia.images.pal.graphics.awt.image.awticccolorspace import AwtIccColorSpace

        if colorspace == AwtColorSpaces.SRgb:
            with AwtColorSpace.__locker:
                if AwtColorSpace.__s_rgb_space is None:
                    AwtColorSpace.__s_rgb_space = AwtIccColorSpace(AwtColorSpaceType.Rgb, 3)
                the_color_space = AwtColorSpace.__s_rgb_space
        elif colorspace == AwtColorSpaces.Gray:
            with AwtColorSpace.__locker:
                if AwtColorSpace.__gray_space is None:
                    AwtColorSpace.__gray_space = AwtIccColorSpace(AwtColorSpaceType.Gray, 1)
                the_color_space = AwtColorSpace.__gray_space
        elif colorspace == AwtColorSpaces.LinearRgb:
            with AwtColorSpace.__locker:
                if AwtColorSpace.__linear_rgb_space is None:
                    AwtColorSpace.__linear_rgb_space = AwtIccColorSpace(AwtColorSpaceType.Rgb, 3, True)
                the_color_space = AwtColorSpace.__linear_rgb_space
        else:
            raise ArgumentException("Unknown color space")
        return the_color_space

    def get_max_value(self, component: int) -> float:
        if component < 0 or component > self.__num_components - 1:
            raise ArgumentException("Component index out of range: " + str(component))
        return 1.0

    def get_min_value(self, component: int) -> float:
        if component < 0 or component > self.__num_components - 1:
            raise ArgumentException("Component index out of range: " + str(component))
        return 0.0

    @property
    def num_components(self) -> int:
        return self.__num_components

    def to_rgb(self, colorvalue: list[float]) -> list[float]:
        raise NotImplementedError

    @property
    def type_(self) -> AwtColorSpaceType:
        return self.__type
