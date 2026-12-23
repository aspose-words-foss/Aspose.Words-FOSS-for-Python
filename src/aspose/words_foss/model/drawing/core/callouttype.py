# generated from process group callouttype
from __future__ import annotations
from enum import IntEnum

class CalloutType(IntEnum):

    RightAngle = 1
    OneSegment = 2
    TwoSegment = 3
    ThreeSegment = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
