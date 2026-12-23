# generated from process group dmlcolorapplicationmethod
from __future__ import annotations
from enum import IntEnum

class DmlColorApplicationMethod(IntEnum):

    Cycle = 0
    Repeat = 1
    Span = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
