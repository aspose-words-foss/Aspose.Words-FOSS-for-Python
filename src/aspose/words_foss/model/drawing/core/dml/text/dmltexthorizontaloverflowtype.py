# generated from process group dmltexthorizontaloverflowtype
from __future__ import annotations
from enum import IntEnum

class DmlTextHorizontalOverflowType(IntEnum):

    Overflow = 0
    Clip = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
