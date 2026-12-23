# generated from process group calloutangle
from __future__ import annotations
from enum import IntEnum

class CalloutAngle(IntEnum):

    Any = 0
    Angle30 = 1
    Angle45 = 2
    Angle60 = 3
    Angle90 = 4
    Angle0 = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
