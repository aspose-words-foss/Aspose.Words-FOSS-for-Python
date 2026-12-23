# generated from process group dmltextstrike
from __future__ import annotations
from enum import IntEnum

class DmlTextStrike(IntEnum):

    No = 0
    Single = 1
    Double = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
