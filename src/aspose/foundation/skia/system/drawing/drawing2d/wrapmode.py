# generated from process group wrapmode
from __future__ import annotations
from enum import IntEnum

class WrapMode(IntEnum):

    Tile = 0
    TileFlipX = 1
    TileFlipY = 2
    TileFlipXY = 3
    Clamp = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
