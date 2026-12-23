# generated from process group cssvaluetype
from __future__ import annotations
from enum import IntEnum

class CssValueType(IntEnum):

    Identifier = 0
    String = 1
    Hash = 2
    Number = 3
    Length = 4
    Percentage = 5
    Uri = 6
    Comma = 7
    Solidus = 8
    Function = 9
    Degree = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
