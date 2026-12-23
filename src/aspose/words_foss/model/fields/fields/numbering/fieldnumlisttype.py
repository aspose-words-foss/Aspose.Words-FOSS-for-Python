# generated from process group fieldnumlisttype
from __future__ import annotations
from enum import IntEnum

class FieldNumListType(IntEnum):

    None_ = 0
    Number = 1
    Outline = 2
    Legal = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
