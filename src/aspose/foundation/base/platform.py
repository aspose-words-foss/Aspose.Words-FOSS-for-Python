# generated from process group platform
from __future__ import annotations
from enum import IntEnum

class Platform(IntEnum):

    Windows = 0
    Unix = 1
    MacOS = 2
    Android = 3
    iOS = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
