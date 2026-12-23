# generated from process group calloutdroptype
from __future__ import annotations
from enum import IntEnum

class CalloutDropType(IntEnum):

    Top = 0
    Center = 1
    Bottom = 2
    Specified = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
