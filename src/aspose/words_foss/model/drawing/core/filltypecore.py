# generated from process group filltypecore
from __future__ import annotations
from enum import IntEnum

class FillTypeCore(IntEnum):

    Solid = 0
    Pattern = 1
    Texture = 2
    Picture = 3
    Shade = 4
    ShadeCenter = 5
    ShadeShape = 6
    ShadeScale = 7
    ShadeTitle = 8
    Background = 9
    ShadeUnscale = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
