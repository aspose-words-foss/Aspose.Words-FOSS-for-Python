# generated from process group tablestyleoverridetype
from __future__ import annotations
from enum import IntEnum

class TableStyleOverrideType(IntEnum):

    None_ = 0
    FirstRow = 1
    FirstColumn = 2
    LastRow = 3
    LastColumn = 4
    OddRowBanding = 5
    OddColumnBanding = 6
    EvenRowBanding = 7
    EvenColumnBanding = 8
    TopLeftCell = 9
    TopRightCell = 10
    BottomLeftCell = 11
    BottomRightCell = 12
    WholeTable = 13

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
