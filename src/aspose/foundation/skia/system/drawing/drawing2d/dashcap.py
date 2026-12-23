# generated from process group dashcap
from __future__ import annotations
from enum import IntEnum

class DashCap(IntEnum):

    Flat = 0
    Round = 2
    Triangle = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
