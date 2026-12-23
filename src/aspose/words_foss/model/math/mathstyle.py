# generated from process group mathstyle
from __future__ import annotations
from enum import IntEnum

class MathStyle(IntEnum):

    Plain = 0
    Bold = 1
    Italic = 2
    BoldItalic = 3
    Default = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
