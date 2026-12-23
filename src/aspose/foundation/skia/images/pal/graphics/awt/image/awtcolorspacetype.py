# generated from process group awtcolorspacetype
from __future__ import annotations
from enum import IntEnum

class AwtColorSpaceType(IntEnum):

    YCbCr = 3
    Rgb = 5
    Gray = 6
    Cmyk = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
