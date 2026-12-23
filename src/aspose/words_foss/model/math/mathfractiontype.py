# generated from process group mathfractiontype
from __future__ import annotations
from enum import IntEnum

class MathFractionType(IntEnum):

    Bar = 0
    Linear = 1
    NoBar = 2
    Skewed = 3
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
