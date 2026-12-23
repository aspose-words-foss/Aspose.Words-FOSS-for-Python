# generated from process group tiffphotometricinterpretationcore
from __future__ import annotations
from enum import IntEnum

class TiffPhotometricInterpretationCore(IntEnum):

    WhiteIsZero = 0
    BlackIsZero = 1
    Rgb = 2
    RgbPalette = 3
    TransparencyMask = 4
    Cmyk = 5
    Ycbcr = 6
    Cielab = 8
    Unspecified = 32767

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
