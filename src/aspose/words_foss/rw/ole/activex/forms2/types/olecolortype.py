# generated from process group olecolortype
from __future__ import annotations
from enum import IntEnum

class OleColorType(IntEnum):

    Default = 0
    PaletteEntry = 1
    RgbColor = 2
    SystemPalette = 128

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
