# generated from process group listmarker
from __future__ import annotations
from enum import IntEnum

class ListMarker(IntEnum):

    None_ = 0
    Minus = 1
    Plus = 2
    Asterisk = 3
    Dot = 4
    Parenthesis = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
