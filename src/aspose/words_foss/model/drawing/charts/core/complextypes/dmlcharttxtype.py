# generated from process group dmlcharttxtype
from __future__ import annotations
from enum import IntEnum

class DmlChartTxType(IntEnum):

    SeriesText = 0
    ChartText = 1
    TextData = 0
    RichText = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
