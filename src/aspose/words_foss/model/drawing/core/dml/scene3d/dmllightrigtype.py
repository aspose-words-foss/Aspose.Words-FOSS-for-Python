# generated from process group dmllightrigtype
from __future__ import annotations
from enum import IntEnum

class DmlLightRigType(IntEnum):

    LegacyFlat1 = 0
    LegacyFlat2 = 1
    LegacyFlat3 = 2
    LegacyFlat4 = 3
    LegacyNormal1 = 4
    LegacyNormal2 = 5
    LegacyNormal3 = 6
    LegacyNormal4 = 7
    LegacyHarsh1 = 8
    LegacyHarsh2 = 9
    LegacyHarsh3 = 10
    LegacyHarsh4 = 11
    ThreePt = 12
    Balanced = 13
    Soft = 14
    Harsh = 15
    Flood = 16
    Contrasting = 17
    Morning = 18
    Sunrise = 19
    Sunset = 20
    Chilly = 21
    Freezing = 22
    Flat = 23
    TwoPt = 24
    Glow = 25
    BrightRoom = 26

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
