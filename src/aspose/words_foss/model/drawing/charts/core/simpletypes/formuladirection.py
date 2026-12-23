# generated from process group formuladirection
from __future__ import annotations
from enum import IntEnum

class FormulaDirection(IntEnum):

    Column = 0
    Row = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
