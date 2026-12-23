# generated from process group awtdatabuffertype
from __future__ import annotations
from enum import IntEnum

class AwtDataBufferType(IntEnum):

    Byte = 0
    Ushort = 1
    Short = 2
    Int = 3
    Float = 4
    Double = 5
    Undefined = 32

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
