# generated from process group filldimensiontype
from __future__ import annotations
from enum import IntEnum

class FillDimensionType(IntEnum):

    Default = 0
    Emu = 1
    Pixel = 2
    ShapeFraction = 3
    FixedAspect = 4
    EmuFixedRatio = 5
    PixelFixedRatio = 6
    ShapeFractionFixedRatio = 7
    FixedRatioEnlarge = 8
    EmuFixedRatioBig = 9
    PixelFixedRatioBig = 10
    ShapeFractionFixedRatioBig = 11

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
