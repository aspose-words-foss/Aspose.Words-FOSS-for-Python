# generated from process group charactercategory
from __future__ import annotations
from enum import IntEnum

class CharacterCategory(IntEnum):

    Other = 0
    FarEast = 1
    ComplexScript = 2
    Ascii = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
