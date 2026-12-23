# generated from process group absolutepositiontableaderchar
from __future__ import annotations
from enum import IntEnum

class AbsolutePositionTabLeaderChar(IntEnum):

    Dot = 0
    Hyphen = 1
    MiddleDot = 2
    None_ = 3
    Underscore = 4
    Default = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
