# generated from process group linejoin
from __future__ import annotations
from enum import IntEnum

class LineJoin(IntEnum):

    Miter = 0
    Bevel = 1
    Round = 2
    MiterClipped = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
