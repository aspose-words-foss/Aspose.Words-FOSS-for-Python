# generated from process group awttransparency
from __future__ import annotations
from enum import IntEnum

class AwtTransparency(IntEnum):

    Opaque = 1
    Bitmask = 2
    Translucent = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
