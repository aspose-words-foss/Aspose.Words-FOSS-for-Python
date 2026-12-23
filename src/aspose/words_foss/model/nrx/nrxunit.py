# generated from process group nrxunit
from __future__ import annotations
from enum import IntEnum

class NrxUnit(IntEnum):

    None_ = 0
    Pica = 1
    Point = 2
    Inch = 3
    Millimeter = 4
    Centimeter = 5
    HalfPoints = 6
    Twips = 7
    HundredthsOfPoint = 8
    Emus = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
