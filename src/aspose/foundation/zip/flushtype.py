# generated from process group flushtype
from __future__ import annotations
from enum import IntEnum

class FlushType(IntEnum):

    None_ = 0
    Partial = 1
    Sync = 2
    Full = 3
    Finish = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
