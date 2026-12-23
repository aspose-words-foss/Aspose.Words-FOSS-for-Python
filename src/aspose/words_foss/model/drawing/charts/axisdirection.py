# generated from process group axisdirection
from __future__ import annotations
from enum import IntEnum

class AxisDirection(IntEnum):

    Unspecified = 0
    X = 1
    Y = 2
    Z = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
