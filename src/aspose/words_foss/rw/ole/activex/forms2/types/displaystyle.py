# generated from process group displaystyle
from __future__ import annotations
from enum import IntEnum

class DisplayStyle(IntEnum):

    Text = 1
    List = 2
    Combo = 3
    CheckBox = 4
    OptionButton = 5
    Toggle = 6
    DropList = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
