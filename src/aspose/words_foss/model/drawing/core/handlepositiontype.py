# generated from process group handlepositiontype
from __future__ import annotations
from enum import IntEnum

class HandlePositionType(IntEnum):

    Unknown = 0
    LeftTop = 1
    RightBottom = 2
    Center = 3
    Formula = 4
    Adjust = 5
    Constant = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
