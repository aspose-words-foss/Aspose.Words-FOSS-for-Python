# generated from process group bwmode
from __future__ import annotations
from enum import IntEnum

class BWMode(IntEnum):

    Color = 0
    Automatic = 1
    GrayScale = 2
    LightGrayScale = 3
    InverseGray = 4
    GrayOutline = 5
    BlackTextLine = 6
    HighContrast = 7
    Black = 8
    White = 9
    DontShow = 10
    Default = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
