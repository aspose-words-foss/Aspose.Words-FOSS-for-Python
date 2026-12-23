# generated from process group charcase
from __future__ import annotations
from enum import IntEnum

class CharCase(IntEnum):

    Default = 0
    Upper = 1
    Lower = 2
    Caps = 3
    FirstCap = 4
    DbChar = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
