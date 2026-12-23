# generated from process group dmlverticalalignment
from __future__ import annotations
from enum import IntEnum

class DmlVerticalAlignment(IntEnum):

    Bottom = 0
    Middle = 1
    None_ = 2
    Top = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
