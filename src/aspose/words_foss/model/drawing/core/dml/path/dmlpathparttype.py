# generated from process group dmlpathparttype
from __future__ import annotations
from enum import IntEnum

class DmlPathPartType(IntEnum):

    ArcTo = 0
    Close = 1
    CubicBezierTo = 2
    LineTo = 3
    MoveTo = 4
    QuadraticBezierTo = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
