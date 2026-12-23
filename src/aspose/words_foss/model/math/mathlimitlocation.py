# generated from process group mathlimitlocation
from __future__ import annotations
from enum import IntEnum

class MathLimitLocation(IntEnum):

    Undefined = -1
    SubscriptSuperscript = 0
    UnderOver = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
