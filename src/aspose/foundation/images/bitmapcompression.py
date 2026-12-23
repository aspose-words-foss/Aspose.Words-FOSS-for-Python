# generated from process group bitmapcompression
from __future__ import annotations
from enum import IntEnum

class BitmapCompression(IntEnum):

    Rgb = 0
    Rle8 = 1
    Rle4 = 2
    BitFields = 3
    Jpeg = 4
    Png = 5
    AlphaBitFields = 6
    Cmyk = 11
    CmykRle8 = 12
    CmykRle4 = 13

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
