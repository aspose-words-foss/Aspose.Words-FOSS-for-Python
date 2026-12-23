# generated from process group fieldupdatestrategy
from __future__ import annotations
from enum import IntEnum

class FieldUpdateStrategy(IntEnum):

    Update = 0
    Defer = 1
    Skip = 2
    Reject = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
