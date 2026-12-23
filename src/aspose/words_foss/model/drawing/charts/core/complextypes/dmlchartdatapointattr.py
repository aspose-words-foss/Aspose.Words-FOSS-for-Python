# generated from process group dmlchartdatapointattr
from __future__ import annotations
from enum import IntEnum

class DmlChartDataPointAttr(IntEnum):

    Index = 0
    Explosion = 1
    InvertIfNegative = 2
    Bubble3D = 3
    Marker = 4
    SpPr = 5
    PictureOptions = 6
    Extensions = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
