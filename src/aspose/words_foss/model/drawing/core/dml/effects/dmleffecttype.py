# generated from process group dmleffecttype
from __future__ import annotations
from enum import IntEnum

class DmlEffectType(IntEnum):

    AlphaBiLevel = 0
    AlphaCeiling = 1
    AlphaFloor = 2
    AlphaInverse = 3
    AlphaModulate = 4
    AlphaModulateFixed = 5
    AlphaReplace = 6
    BiLevel = 7
    Blur = 8
    ColorChange = 9
    ColorReplace = 10
    Duotone = 11
    FillOverlay = 12
    GrayScale = 13
    HueSaturationLuminance = 14
    Luminance = 15
    Tint = 16

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
