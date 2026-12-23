# generated from process group dmlfilltype
from __future__ import annotations
from enum import IntEnum

class DmlFillType(IntEnum):

    BlipFill = 0
    GradientFill = 1
    GroupFill = 2
    NoFill = 3
    PatternFill = 4
    SolidFill = 5
    StyleFill = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
