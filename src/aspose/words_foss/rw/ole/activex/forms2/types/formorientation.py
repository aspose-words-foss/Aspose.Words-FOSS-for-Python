# generated from process group formorientation
from __future__ import annotations
from enum import IntEnum

class FormOrientation(IntEnum):

    Vertical = 0
    Horizontal = 1
    Auto = 4294967295

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
