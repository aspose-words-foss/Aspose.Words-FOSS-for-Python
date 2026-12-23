# generated from process group trendlinetype
from __future__ import annotations
from enum import IntEnum

class TrendlineType(IntEnum):

    Exponential = 0
    Linear = 1
    Logarithmic = 2
    MovingAverage = 3
    Polynomial = 4
    Power = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
