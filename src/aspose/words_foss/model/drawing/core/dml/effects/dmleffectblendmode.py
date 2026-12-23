# generated from process group dmleffectblendmode
from __future__ import annotations
from enum import IntEnum

class DmlEffectBlendMode(IntEnum):

    Darken = 0
    Lighten = 1
    Multiply = 2
    Overlay = 3
    Screen = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
