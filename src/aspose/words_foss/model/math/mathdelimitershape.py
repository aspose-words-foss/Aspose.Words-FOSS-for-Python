# generated from process group mathdelimitershape
from __future__ import annotations
from enum import IntEnum

class MathDelimiterShape(IntEnum):

    Centered = 0
    Match = 1
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
