# generated from process group serieslayout
from __future__ import annotations
from enum import IntEnum

class SeriesLayout(IntEnum):

    BoxWhisker = 0
    ClusteredColumn = 1
    Funnel = 2
    ParetoLine = 3
    RegionMap = 4
    Sunburst = 5
    Treemap = 6
    Waterfall = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
