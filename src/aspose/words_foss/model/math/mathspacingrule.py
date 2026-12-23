# generated from process group mathspacingrule
from __future__ import annotations
from enum import IntEnum

class MathSpacingRule(IntEnum):

    Single = 0
    OneAndHalf = 1
    Double = 2
    Exactly = 3
    Multiple = 4
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
