# generated from process group dmlchartmarkerattr
from __future__ import annotations
from enum import IntEnum

class DmlChartMarkerAttr(IntEnum):

    Symbol = 0
    Size = 1
    SpPr = 2
    Extensions = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
