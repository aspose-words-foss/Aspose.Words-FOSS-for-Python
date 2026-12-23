# generated from process group blockaction
from __future__ import annotations
from enum import IntEnum

class BlockAction(IntEnum):

    None_ = 0
    Remove = 1
    Exclude = 2
    ReparseListItem = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
