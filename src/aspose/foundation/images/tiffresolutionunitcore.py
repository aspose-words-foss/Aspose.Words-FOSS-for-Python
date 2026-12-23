# generated from process group tiffresolutionunitcore
from __future__ import annotations
from enum import IntEnum

class TiffResolutionUnitCore(IntEnum):

    None_ = 1
    Inch = 2
    Centimeter = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
