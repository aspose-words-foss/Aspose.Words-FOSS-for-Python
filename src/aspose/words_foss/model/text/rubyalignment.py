# generated from process group rubyalignment
from __future__ import annotations
from enum import IntEnum

class RubyAlignment(IntEnum):

    Center = 0
    DistributeLetter = 1
    DistributeSpace = 2
    Left = 3
    Right = 4
    RightVertical = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
