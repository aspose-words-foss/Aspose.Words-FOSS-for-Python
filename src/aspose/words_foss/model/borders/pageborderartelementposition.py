# generated from process group pageborderartelementposition
from __future__ import annotations
from enum import IntEnum

class PageBorderArtElementPosition(IntEnum):

    First = 0
    Middle = 1
    Last = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
