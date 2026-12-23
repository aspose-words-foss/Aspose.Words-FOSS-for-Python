# generated from process group dmltileflipmode
from __future__ import annotations
from enum import IntEnum

class DmlTileFlipMode(IntEnum):

    None_ = 0
    Horizontal = 1
    Vertical = 2
    HorizontalAndVertical = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
