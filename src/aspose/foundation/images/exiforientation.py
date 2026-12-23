# generated from process group exiforientation
from __future__ import annotations
from enum import IntEnum

class ExifOrientation(IntEnum):

    Horizontal = 1
    MirrorHorizontal = 2
    Rotate = 3
    Mirror = 4
    MirrorHorizontalAndRotate270 = 5
    Rotate90 = 6
    MirrorHorizontalAndRotate90 = 7
    Rotate270 = 8

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
