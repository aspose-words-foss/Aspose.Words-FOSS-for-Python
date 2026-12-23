# generated from process group awtcolorspaces
from __future__ import annotations
from enum import IntEnum

class AwtColorSpaces(IntEnum):

    SRgb = 1000
    LinearRgb = 1004
    Gray = 1003

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
