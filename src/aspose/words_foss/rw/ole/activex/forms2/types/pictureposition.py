# generated from process group pictureposition
from __future__ import annotations
from enum import IntEnum

class PicturePosition(IntEnum):

    LeftTop = 131072
    LeftCenter = 327683
    LeftBottom = 524294
    RightTop = 2
    RightCenter = 196613
    RightBottom = 393224
    AboveLeft = 393216
    AboveCenter = 458753
    AboveRight = 524290
    BelowLeft = 6
    BelowCenter = 65543
    BelowRight = 131080
    Center = 262148

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
