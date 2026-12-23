# generated from process group letterform
from __future__ import annotations
from enum import IntEnum

class LetterForm(IntEnum):

    Initial = 0
    Medial = 1
    Final = 2
    Isolated = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
