# generated from process group txtlinetype
from __future__ import annotations
from enum import IntEnum

class TxtLineType(IntEnum):

    TextLine = 0
    NumberingLine = 1
    Eof = 2
    EmptyLine = 3
    DelimiterLine = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
