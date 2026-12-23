# generated from process group dmlfontalignment
from __future__ import annotations
from enum import IntEnum

class DmlFontAlignment(IntEnum):

    Automatic = 0
    Top = 1
    Center = 2
    Baseline = 3
    Bottom = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
