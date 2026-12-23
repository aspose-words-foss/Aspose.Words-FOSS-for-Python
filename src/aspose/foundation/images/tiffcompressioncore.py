# generated from process group tiffcompressioncore
from __future__ import annotations
from enum import IntEnum

class TiffCompressionCore(IntEnum):

    None_ = 1
    Rle = 2
    Lzw = 5
    Ccitt3 = 3
    Ccitt4 = 4
    Jpeg = 6
    PackBits = 32773

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
