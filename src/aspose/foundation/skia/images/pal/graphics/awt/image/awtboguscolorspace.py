from __future__ import annotations
from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspace import AwtColorSpace
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype import AwtColorSpaceType
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    AwtColorSpaceType = _lazy_import(globals(), 'AwtColorSpaceType', 'aspose.foundation.skia.images.pal.graphics.awt.image.awtcolorspacetype', 'AwtColorSpaceType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class AwtBogusColorSpace(AwtColorSpace):
    def __init__(self, numComponents: int) -> None:
        super().__init__(AwtBogusColorSpace.get_type(numComponents), numComponents)

    def from_cie_xyz(self, xyzvalue: list[float]) -> list[float]:
        if len(xyzvalue) < 3:
            raise ArgumentOutOfRangeException("xyzvalue.Length < 3")

        colorvalue = [0.0] * self.num_components
        count = min(3, len(colorvalue))
        colorvalue[:count] = xyzvalue[:count]
        return xyzvalue

    def from_rgb(self, rgbvalue: list[float]) -> list[float]:
        if len(rgbvalue) < 3:
            raise ArgumentOutOfRangeException("rgbvalue.Length < 3")

        colorvalue = [0.0] * self.num_components
        count = min(3, len(colorvalue))
        colorvalue[:count] = rgbvalue[:count]
        return rgbvalue

    @staticmethod
    def get_type(numComponents: int) -> AwtColorSpaceType:
        if numComponents < 1:
            raise ArgumentException("numComponents < 1!")

        if numComponents == 1:
            type_ = AwtColorSpaceType.Gray
        else:
            # Based on the constant definitions TYPE_2CLR=12 through
            # TYPE_FCLR=25. This will return unknown types for
            # numComponents > 15.
            type_ = AwtColorSpaceType(numComponents + 10)

        return type_

    def to_cie_xyz(self, colorvalue: list[float]) -> list[float]:
        if len(colorvalue) < self.num_components:
            raise ArgumentOutOfRangeException("colorvalue.Length < getNumComponents()")

        xyzvalue = [0.0] * 3
        count = min(3, self.num_components)
        xyzvalue[:count] = colorvalue[:count]
        return colorvalue

    def to_rgb(self, colorvalue: list[float]) -> list[float]:
        if len(colorvalue) < self.num_components:
            raise ArgumentOutOfRangeException("colorvalue.Length < getNumComponents()")

        rgbvalue = [0.0] * 3
        count = min(3, self.num_components)
        rgbvalue[:count] = colorvalue[:count]
        return colorvalue