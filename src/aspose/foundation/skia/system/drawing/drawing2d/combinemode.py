# generated from process group combinemode
from __future__ import annotations
from enum import IntEnum

class CombineMode(IntEnum):

    Replace = 0
    Intersect = 1
    Union = 2
    Xor = 3
    Exclude = 4
    Complement = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
