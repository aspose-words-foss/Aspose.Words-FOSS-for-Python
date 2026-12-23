# generated from process group unicodedecompositiontype
from __future__ import annotations
from enum import IntEnum

class UnicodeDecompositionType(IntEnum):

    None_ = 0
    Font = 1
    NoBreak = 2
    Initial = 3
    Medial = 4
    Final = 5
    Isolated = 6
    Circle = 7
    Super = 8
    Sub = 9
    Vertical = 10
    Wide = 11
    Narrow = 12
    Small = 13
    Square = 14
    Fraction = 15
    Compat = 16

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
