# generated from process group regionlabellayout
from __future__ import annotations
from enum import IntEnum

class RegionLabelLayout(IntEnum):

    None_ = 0
    BestFitOnly = 1
    ShowAll = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
