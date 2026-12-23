# generated from process group blockstate
from __future__ import annotations
from enum import IntEnum

class BlockState(IntEnum):

    NeedMore = 0
    BlockDone = 1
    FinishStarted = 2
    FinishDone = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
