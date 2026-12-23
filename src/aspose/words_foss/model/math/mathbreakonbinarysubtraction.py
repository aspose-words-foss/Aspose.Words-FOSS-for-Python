# generated from process group mathbreakonbinarysubtraction
from __future__ import annotations
from enum import IntEnum

class MathBreakOnBinarySubtraction(IntEnum):

    MinusMinus = 0
    PlusMinus = 1
    MinusPlus = 2
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
