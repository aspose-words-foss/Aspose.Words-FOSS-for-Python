# generated from process group cssunit
from __future__ import annotations
from enum import IntEnum

class CssUnit(IntEnum):

    None_ = 0
    In = 1
    Cm = 2
    Mm = 3
    Pt = 4
    Pc = 5
    Px = 6
    Em = 7
    Ex = 8
    Rem = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
