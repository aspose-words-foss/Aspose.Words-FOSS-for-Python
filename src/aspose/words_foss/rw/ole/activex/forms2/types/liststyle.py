# generated from process group liststyle
from __future__ import annotations
from enum import IntEnum

class ListStyle(IntEnum):

    Plain = 0
    Option = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
