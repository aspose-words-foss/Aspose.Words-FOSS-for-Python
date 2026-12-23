# generated from process group multipagelayoutmode
from __future__ import annotations
from enum import IntEnum

class MultiPageLayoutMode(IntEnum):

    SinglePage = 0
    Vertical = 1
    Horizontal = 2
    Grid = 3
    TiffFrames = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
