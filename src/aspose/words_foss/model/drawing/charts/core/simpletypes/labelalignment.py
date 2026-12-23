# generated from process group labelalignment
from __future__ import annotations
from enum import IntEnum

class LabelAlignment(IntEnum):

    Default = 0
    Center = 1
    Left = 2
    Right = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
