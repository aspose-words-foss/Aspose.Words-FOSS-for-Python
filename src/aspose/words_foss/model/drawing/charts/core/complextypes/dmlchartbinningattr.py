# generated from process group dmlchartbinningattr
from __future__ import annotations
from enum import IntEnum

class DmlChartBinningAttr(IntEnum):

    BinSize = 0
    BinCount = 1
    IntervalClosed = 2
    Underflow = 3
    Overflow = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
