# generated from process group dropbuttonstyle
from __future__ import annotations
from enum import IntEnum

class DropButtonStyle(IntEnum):

    Plain = 0
    Arrow = 1
    Ellipsis = 2
    Reduce = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
