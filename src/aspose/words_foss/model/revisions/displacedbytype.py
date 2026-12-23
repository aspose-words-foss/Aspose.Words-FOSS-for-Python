# generated from process group displacedbytype
from __future__ import annotations
from enum import IntEnum

class DisplacedByType(IntEnum):

    Next = 0
    Prev = 1
    Unspecified = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
