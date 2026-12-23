# generated from process group dmlbreakpoint
from __future__ import annotations
from enum import IntEnum

class DmlBreakpoint(IntEnum):

    Balanced = 0
    EndOfCanvas = 1
    Fixed = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
