# generated from process group transitioneffect
from __future__ import annotations
from enum import IntEnum

class TransitionEffect(IntEnum):

    None_ = 0
    CoverUp = 1
    CoverRightUp = 2
    CoverRight = 3
    CoverRightDown = 4
    CoverDown = 5
    CoverLeftDown = 6
    CoverLeft = 7
    CoverLeftUp = 8
    PushUp = 9
    PushRight = 10
    PushDown = 11
    PushLeft = 12

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
