# generated from process group scatterstyle
from __future__ import annotations
from enum import IntEnum

class ScatterStyle(IntEnum):

    Line = 0
    LineMarker = 1
    Marker = 2
    None_ = 3
    Smooth = 4
    SmoothMarker = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
