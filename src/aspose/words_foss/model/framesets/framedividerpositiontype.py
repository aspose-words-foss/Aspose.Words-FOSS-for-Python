# generated from process group framedividerpositiontype
from __future__ import annotations
from enum import IntEnum

class FrameDividerPositionType(IntEnum):

    None_ = 0
    Pixel = 1
    Percentage = 2
    Relative = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
