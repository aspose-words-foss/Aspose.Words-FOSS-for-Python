# generated from process group penalignment
from __future__ import annotations
from enum import IntEnum

class PenAlignment(IntEnum):

    Center = 0
    Inset = 1
    Left = 2
    Outset = 3
    Right = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
