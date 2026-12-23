# generated from process group dmlcolormodifiertype
from __future__ import annotations
from enum import IntEnum

class DmlColorModifierType(IntEnum):

    Alpha = 0
    AlphaModulation = 1
    AlphaOffset = 2
    Blue = 3
    BlueModulation = 4
    BlueOffset = 5
    Complement = 6
    Gamma = 7
    Gray = 8
    Green = 9
    GreenModulation = 10
    GreenOffset = 11
    Hue = 12
    HueModulation = 13
    HueOffset = 14
    Inverse = 15
    InverseGamma = 16
    Luminance = 17
    LuminanceModulation = 18
    LuminanceOffset = 19
    Red = 20
    RedModulation = 21
    RedOffset = 22
    Saturation = 23
    SaturationModulation = 24
    SaturationOffset = 25
    Shade = 26
    Tint = 27
    ComplexColorModifier = 28

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
