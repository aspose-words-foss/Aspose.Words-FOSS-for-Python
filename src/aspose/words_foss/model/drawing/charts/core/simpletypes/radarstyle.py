# generated from process group radarstyle
from __future__ import annotations
from enum import IntEnum

class RadarStyle(IntEnum):

    Filled = 0
    Marker = 1
    Standard = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
