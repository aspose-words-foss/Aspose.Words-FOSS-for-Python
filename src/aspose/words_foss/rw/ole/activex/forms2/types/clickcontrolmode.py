# generated from process group clickcontrolmode
from __future__ import annotations
from enum import IntEnum

class ClickControlMode(IntEnum):

    InsertionPoint = 0
    SelectThenInsert = 1
    Inherit = 254
    Default = 255

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
