# generated from process group tablestate
from __future__ import annotations
from enum import IntEnum

class TableState(IntEnum):

    None_ = 0
    InTable = 1
    InRow = 2
    InCell = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
