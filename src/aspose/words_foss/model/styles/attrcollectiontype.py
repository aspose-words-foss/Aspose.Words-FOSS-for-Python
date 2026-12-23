# generated from process group attrcollectiontype
from __future__ import annotations
from enum import IntEnum

class AttrCollectionType(IntEnum):

    RunPr = 0
    ParaPr = 1
    CellPr = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
