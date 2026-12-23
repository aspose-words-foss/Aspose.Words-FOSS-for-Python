# generated from process group loadmode
from __future__ import annotations
from enum import IntEnum

class LoadMode(IntEnum):

    Normal = 0
    SkipFormatting = 1
    RawText = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
