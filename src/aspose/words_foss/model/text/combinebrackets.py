# generated from process group combinebrackets
from __future__ import annotations
from enum import IntEnum

class CombineBrackets(IntEnum):

    None_ = 0
    Round = 1
    Square = 2
    Angle = 3
    Curly = 4
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
