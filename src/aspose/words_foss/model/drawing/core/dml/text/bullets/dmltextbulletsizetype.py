# generated from process group dmltextbulletsizetype
from __future__ import annotations
from enum import IntEnum

class DmlTextBulletSizeType(IntEnum):

    FolowText = 0
    Points = 1
    Percentage = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
