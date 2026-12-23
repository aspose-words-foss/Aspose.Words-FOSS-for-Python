# generated from process group warningtypecore
from __future__ import annotations
from enum import IntEnum

class WarningTypeCore(IntEnum):

    DataLoss = 0
    MajorFormattingLoss = 1
    MinorFormattingLoss = 2
    FontSubstitution = 3
    UnexpectedContent = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
