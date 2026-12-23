# generated from process group dmlcolortype
from __future__ import annotations
from enum import IntEnum

class DmlColorType(IntEnum):

    HexRgbColor = 0
    HslColor = 1
    PercentageRgbColor = 2
    PlaceholderColor = 3
    PresetColor = 4
    SchemeColor = 5
    SystemColor = 6
    ChartStyleColor = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
