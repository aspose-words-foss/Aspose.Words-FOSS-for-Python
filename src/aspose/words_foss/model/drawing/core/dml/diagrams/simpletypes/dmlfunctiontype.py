# generated from process group dmlfunctiontype
from __future__ import annotations
from enum import IntEnum

class DmlFunctionType(IntEnum):

    Count = 0
    Depth = 1
    MaxDepth = 2
    Position = 3
    PositionEven = 4
    PositionOdd = 5
    ReversePosition = 6
    Variable = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
