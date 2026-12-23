# generated from process group dimensiontype
from __future__ import annotations
from enum import IntEnum

class DimensionType(IntEnum):

    Value = 0
    X = 1
    Y = 2
    Size = 3
    Category = 4
    ColorValue = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
