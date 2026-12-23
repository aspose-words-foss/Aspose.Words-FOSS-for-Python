# generated from process group specialeffect
from __future__ import annotations
from enum import IntEnum

class SpecialEffect(IntEnum):

    Flat = 0
    Raised = 1
    Sunken = 2
    Etched = 3
    Bump = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
