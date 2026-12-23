# generated from process group dmlconnectorpoint
from __future__ import annotations
from enum import IntEnum

class DmlConnectorPoint(IntEnum):

    Auto = 0
    BottomCenter = 1
    BottomLeft = 2
    BottomRight = 3
    Center = 4
    MiddleLeft = 5
    MiddleRight = 6
    Radial = 7
    TopCenter = 8
    TopLeft = 9
    TopRight = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
