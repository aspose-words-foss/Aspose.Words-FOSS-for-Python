# generated from process group shadowtypecore
from __future__ import annotations
from enum import IntEnum

class ShadowTypeCore(IntEnum):

    Offset = 0
    Double = 1
    Rich = 2
    Shape = 3
    Drawing = 4
    EmbossOrEngrave = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
