# generated from process group mathposition
from __future__ import annotations
from enum import IntEnum

class MathPosition(IntEnum):

    Top = 0
    Bottom = 1
    Default = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
