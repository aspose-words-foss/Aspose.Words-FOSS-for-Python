# generated from process group mathbasejustification
from __future__ import annotations
from enum import IntEnum

class MathBaseJustification(IntEnum):

    Top = 0
    Bottom = 1
    Center = 2
    Default = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
