# generated from process group dmlanimone
from __future__ import annotations
from enum import IntEnum

class DmlAnimOne(IntEnum):

    None_ = 0
    One = 1
    Branch = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
