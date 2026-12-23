# generated from process group cellenumerationdirection
from __future__ import annotations
from enum import IntEnum

class CellEnumerationDirection(IntEnum):

    Up = 0
    Down = 1
    Left = 2
    Right = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
