# generated from process group htmltokentype
from __future__ import annotations
from enum import IntEnum

class HtmlTokenType(IntEnum):

    Text = 0
    Comment = 1
    Doctype = 2
    Tag = 3
    EndOfFile = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
