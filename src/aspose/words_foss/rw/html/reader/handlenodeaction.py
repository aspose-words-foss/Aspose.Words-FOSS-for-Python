# generated from process group handlenodeaction
from __future__ import annotations
from enum import IntEnum

class HandleNodeAction(IntEnum):

    NotHandled = 0
    HandledTraverseChildren = 1
    HandledSkipChildren = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
