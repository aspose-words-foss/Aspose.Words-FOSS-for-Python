# generated from process group mathbreakonbinary
from __future__ import annotations
from enum import IntEnum

class MathBreakOnBinary(IntEnum):

    Before = 0
    After = 1
    Repeat = 2
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
