# generated from process group documentpositionmovement
from __future__ import annotations
from enum import IntEnum

class DocumentPositionMovement(IntEnum):

    None_ = 0
    Inside = 1
    StartEnd = 2
    Sibling = 3
    Above = 4
    Below = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
