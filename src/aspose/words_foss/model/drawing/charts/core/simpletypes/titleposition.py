# generated from process group titleposition
from __future__ import annotations
from enum import IntEnum

class TitlePosition(IntEnum):

    Top = 0
    Bottom = 1
    Left = 2
    Right = 3
    TopRight = 4
    BottomRight = 5
    LeftTop = 6
    RightTop = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
