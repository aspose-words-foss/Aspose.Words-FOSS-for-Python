# generated from process group operation
from __future__ import annotations
from enum import IntEnum

class Operation(IntEnum):

    Sum = 0
    Prod = 1
    Mid = 2
    Abs = 3
    Min = 4
    Max = 5
    If = 6
    Mod = 7
    Atan2 = 8
    Sin = 9
    Cos = 10
    CosAtan2 = 11
    SinAtan2 = 12
    Sqrt = 13
    SumAngle = 14
    Ellipse = 15
    Tan = 16

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
