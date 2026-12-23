# generated from process group dmlfonttype
from __future__ import annotations
from enum import IntEnum

class DmlFontType(IntEnum):

    Latin = 0
    EastAsian = 1
    Symbol = 2
    ComplexScript = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
