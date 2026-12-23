# generated from process group cssboxmarginside
from __future__ import annotations
from enum import IntEnum

class CssBoxMarginSide(IntEnum):

    Left = 0
    Right = 1
    Top = 2
    Bottom = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
