# generated from process group dmlcharttrendlineattr
from __future__ import annotations
from enum import IntEnum

class DmlChartTrendlineAttr(IntEnum):

    Backward = 0
    DispEq = 1
    DispRSqr = 2
    Forward = 3
    Intercept = 4
    Name = 5
    Order = 6
    Period = 7
    SpPr = 8
    TrendlineLbl = 9
    TrendlineType = 10
    Extensions = 11

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
