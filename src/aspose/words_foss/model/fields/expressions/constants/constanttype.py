# generated from process group constanttype
from __future__ import annotations
from enum import IntEnum

class ConstantType(IntEnum):

    Null = 0
    Int32 = 1
    Double = 2
    DateTime = 3
    Boolean = 4
    String = 5
    Aggregate = 6
    Error = 7
    NullCellReference = 8

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
