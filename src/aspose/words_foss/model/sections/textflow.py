# generated from process group textflow
from __future__ import annotations
from enum import IntEnum

class TextFlow(IntEnum):

    Horizontal = 0
    Vertical = 1
    LrBt = 2
    RlTb = 3
    HorizontalRotatedFarEast = 4
    VNonV = 5
    VerticalRotatedFarEast = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
