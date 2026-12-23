from __future__ import annotations
import math
import threading

from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces import AwtColorSpaces
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
else:
    AwtColorSpaces = _lazy_import(globals(), 'AwtColorSpaces', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspaces', 'AwtColorSpaces')
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')


class AwtSimpleCmykColorSpace(AwtColorSpace):
    __power_1: float = 1.0 / 2.4
    __instance: AwtColorSpace = None
    __locker: threading.RLock = threading.RLock()

    def __init__(self) -> None:
        super().__init__(AwtColorSpaceType.Cmyk, 4)
        self.__rgb_color_space: AwtColorSpace = AwtColorSpace.get_instance(
            AwtColorSpaces.LinearRgb
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def equals(self, o: object) -> bool:
        return o is not None and isinstance(o, AwtSimpleCmykColorSpace)

    def get_hash_code(self) -> int:
        return object.__hash__(self)

    @staticmethod
    def instance() -> AwtColorSpace:
        with AwtSimpleCmykColorSpace.__locker:
            if AwtSimpleCmykColorSpace.__instance is None:
                AwtSimpleCmykColorSpace.__instance = AwtSimpleCmykColorSpace()
        return AwtSimpleCmykColorSpace.__instance

    def from_rgb(self, rgbvalue: list[float]) -> list[float]:
        # Convert from sRGB to linear RGB.
        for i in range(3):
            if rgbvalue[i] < 0.040449936:
                rgbvalue[i] /= 12.92
            else:
                rgbvalue[i] = math.pow((rgbvalue[i] + 0.055) / 1.055, 2.4)

        # Convert from linear RGB to CMYK.
        c = 1.0 - rgbvalue[0]
        m = 1.0 - rgbvalue[1]
        y = 1.0 - rgbvalue[2]
        k = min(c, min(m, y))

        # If K == 1.0, then C = M = Y = 1.0.
        if k != 1.0:
            k1 = 1.0 - k

            c = (c - k) / k1
            m = (m - k) / k1
            y = (y - k) / k1
        else:
            c = m = y = 0.0

        return [c, m, y, k]

    def to_rgb(self, colorvalue: list[float]) -> list[float]:
        c = colorvalue[0]
        m = colorvalue[1]
        y = colorvalue[2]
        k = colorvalue[3]

        k1 = 1.0 - k

        # Convert from CMYK to linear RGB.
        rgbvalue = [k1 * (1.0 - c), k1 * (1.0 - m), k1 * (1.0 - y)]

        # Convert from linear RGB to sRGB.
        for i in range(3):
            v = rgbvalue[i]

            if v < 0.0:
                v = 0.0

            if v < 0.0031308:
                rgbvalue[i] = 12.92 * v
            else:
                if v > 1.0:
                    v = 1.0

                rgbvalue[i] = (
                    1.055 * math.pow(v, AwtSimpleCmykColorSpace.__power_1) - 0.055
                )

        return rgbvalue