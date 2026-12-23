# generated from process group errorvaluetype
from __future__ import annotations
from enum import IntEnum

class ErrorValueType(IntEnum):

    CustomErrorBars = 0
    FixedValue = 1
    Percentage = 2
    StandardDeviation = 3
    StandardError = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
