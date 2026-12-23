# generated from process group listtype
from __future__ import annotations
from enum import IntEnum

class ListType(IntEnum):

    SingleLevel = 0
    MultiLevel = 1
    HybridMultiLevel = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
