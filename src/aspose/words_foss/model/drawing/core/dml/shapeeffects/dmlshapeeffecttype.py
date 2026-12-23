# generated from process group dmlshapeeffecttype
from __future__ import annotations
from enum import IntEnum

class DmlShapeEffectType(IntEnum):

    FillOverlay = 0
    InnerShadow = 1
    PresetShadow = 2
    SoftEdges = 3
    Blur = 4
    Glow = 5
    OuterShadow = 6
    Reflection = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
