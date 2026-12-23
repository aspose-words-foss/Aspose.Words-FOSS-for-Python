# generated from process group htmlelementpart
from __future__ import annotations
from enum import IntEnum

class HtmlElementPart(IntEnum):

    Element = 0
    Before = 1
    After = 2
    FirstLetter = 3
    FirstLine = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
