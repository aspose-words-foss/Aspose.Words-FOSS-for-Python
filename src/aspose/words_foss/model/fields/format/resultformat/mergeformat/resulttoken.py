# generated from process group resulttoken
from __future__ import annotations
from enum import IntEnum

class ResultToken(IntEnum):

    Undefined = 0
    WordCharacter = 1
    Space = 2
    Separator = 3
    PargaraphBreak = 4
    Table = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
