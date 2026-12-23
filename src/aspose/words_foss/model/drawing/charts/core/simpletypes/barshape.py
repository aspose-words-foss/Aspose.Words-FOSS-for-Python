# generated from process group barshape
from __future__ import annotations
from enum import IntEnum

class BarShape(IntEnum):

    Box = 0
    Cone = 1
    ConeToMax = 2
    Cylinder = 3
    Pyramid = 4
    PyramidToMax = 5
    None_ = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
