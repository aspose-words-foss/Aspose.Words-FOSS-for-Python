# generated from process group dmlbevelpresettype
from __future__ import annotations
from enum import IntEnum

class DmlBevelPresetType(IntEnum):

    RelaxedInset = 0
    Circle = 1
    Slope = 2
    Cross = 3
    Angle = 4
    SoftRound = 5
    Convex = 6
    CoolSlant = 7
    Divot = 8
    Riblet = 9
    HardEdge = 10
    ArtDeco = 11

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
