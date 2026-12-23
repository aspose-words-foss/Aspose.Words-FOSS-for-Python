# generated from process group subdoctype
from __future__ import annotations
from enum import IntEnum

class SubDocType(IntEnum):

    Main = 0
    Footnote = 1
    Header = 2
    Comment = 3
    Endnote = 4
    Textbox = 5
    HeaderTextBox = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
