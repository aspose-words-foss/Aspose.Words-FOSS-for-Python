# generated from process group colormodel
from __future__ import annotations
from enum import IntEnum

class ColorModel(IntEnum):

    Rgb = 0
    Indexed = 1
    GrayScale = 2
    Cmyk = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
