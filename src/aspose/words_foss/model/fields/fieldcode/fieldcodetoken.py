# generated from process group fieldcodetoken
from __future__ import annotations
from enum import IntEnum

class FieldCodeToken(IntEnum):

    TextChar = 0
    NonTextNode = 1
    Paragraph = 2
    Section = 3
    ChildFieldStart = 4
    ChildFieldSeparator = 5
    ChildFieldEnd = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
