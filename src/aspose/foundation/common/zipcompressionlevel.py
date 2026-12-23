# generated from process group zipcompressionlevel
from __future__ import annotations
from enum import IntEnum

class ZipCompressionLevel(IntEnum):

    None_ = 0
    Level0 = 0
    BestSpeed = 1
    Level1 = 1
    Level2 = 2
    Level3 = 3
    Level4 = 4
    Level5 = 5
    Default = 6
    Level6 = 6
    Level7 = 7
    Level8 = 8
    BestCompression = 9
    Level9 = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
