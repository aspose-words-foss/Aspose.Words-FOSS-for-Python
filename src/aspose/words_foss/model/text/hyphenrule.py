# generated from process group hyphenrule
from __future__ import annotations
from enum import IntEnum

class HyphenRule(IntEnum):

    None_ = 0
    Normal = 1
    AddBefore = 2
    ChangeBefore = 3
    DeleteBefore = 4
    ChangeAfter = 5
    DeleteAndChange = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
