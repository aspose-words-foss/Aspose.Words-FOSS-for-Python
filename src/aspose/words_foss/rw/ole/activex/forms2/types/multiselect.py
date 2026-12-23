# generated from process group multiselect
from __future__ import annotations
from enum import IntEnum

class MultiSelect(IntEnum):

    Single = 0
    Multi = 1
    Extended = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
