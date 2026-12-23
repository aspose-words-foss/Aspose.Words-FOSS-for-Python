# generated from process group dmlpathfillmode
from __future__ import annotations
from enum import IntEnum

class DmlPathFillMode(IntEnum):

    Darken = 0
    DarkenLess = 1
    Lighten = 2
    LightenLess = 3
    None_ = 4
    Norm = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
