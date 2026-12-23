# generated from process group dmlhierbranchstyle
from __future__ import annotations
from enum import IntEnum

class DmlHierBranchStyle(IntEnum):

    Left = 0
    Right = 1
    Hanging = 2
    Standard = 3
    Initial = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
