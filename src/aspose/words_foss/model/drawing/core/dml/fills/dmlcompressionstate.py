# generated from process group dmlcompressionstate
from __future__ import annotations
from enum import IntEnum

class DmlCompressionState(IntEnum):

    Email = 0
    Screen = 1
    Print = 2
    HighQualityPrint = 3
    None_ = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
