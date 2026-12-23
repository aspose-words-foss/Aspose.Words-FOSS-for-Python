# generated from process group dmlnodeverticalalignment
from __future__ import annotations
from enum import IntEnum

class DmlNodeVerticalAlignment(IntEnum):

    Bottom = 0
    Middle = 1
    Top = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
