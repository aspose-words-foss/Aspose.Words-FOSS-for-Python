# generated from process group dmllightrigdirection
from __future__ import annotations
from enum import IntEnum

class DmlLightRigDirection(IntEnum):

    TopLeft = 0
    Top = 1
    TopRight = 2
    Left = 3
    Right = 4
    BottomLeft = 5
    Bottom = 6
    BottomRight = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
