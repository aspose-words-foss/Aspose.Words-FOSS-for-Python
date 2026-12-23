# generated from process group dmlchartserieslayoutattr
from __future__ import annotations
from enum import IntEnum

class DmlChartSeriesLayoutAttr(IntEnum):

    ParentLabelLayout = 0
    RegionLabelLayout = 1
    IsConnectorLinesVisible = 2
    IsMeanLineVisible = 3
    IsMeanMarkerVisible = 4
    IsNonOutliersVisible = 5
    IsOutliersVisible = 6
    IsAggregation = 7
    Binning = 8
    Geography = 9
    QuartileMethod = 10
    Subtotals = 11
    Extensions = 12

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
