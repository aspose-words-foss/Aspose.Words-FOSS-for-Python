# generated from process group linecap
from __future__ import annotations
from enum import IntEnum

class LineCap(IntEnum):

    AnchorMask = 240
    ArrowAnchor = 20
    Custom = 255
    DiamondAnchor = 19
    Flat = 0
    NoAnchor = 16
    Round = 2
    RoundAnchor = 18
    Square = 1
    SquareAnchor = 17
    Triangle = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
