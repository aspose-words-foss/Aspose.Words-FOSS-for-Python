# generated from process group picturealignment
from __future__ import annotations
from enum import IntEnum

class PictureAlignment(IntEnum):

    TopLeft = 0
    TopRight = 1
    Center = 2
    BottomLeft = 3
    BottomRight = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
