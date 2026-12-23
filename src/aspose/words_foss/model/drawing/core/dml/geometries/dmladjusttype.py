# generated from process group dmladjusttype
from __future__ import annotations
from enum import IntEnum

class DmlAdjustType(IntEnum):

    Unknown = 0
    Angle = 1
    Coordinate = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
