# generated from process group tabstyle
from __future__ import annotations
from enum import IntEnum

class TabStyle(IntEnum):

    Tabs = 0
    Buttons = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
