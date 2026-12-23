# generated from process group grouping
from __future__ import annotations
from enum import IntEnum

class Grouping(IntEnum):

    Clustered = 0
    PercentStacked = 1
    Stacked = 2
    Standard = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
