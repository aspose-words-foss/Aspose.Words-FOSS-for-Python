# generated from process group linefilltype
from __future__ import annotations
from enum import IntEnum

class LineFillType(IntEnum):

    Solid = 0
    Pattern = 1
    Texture = 2
    Picture = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
