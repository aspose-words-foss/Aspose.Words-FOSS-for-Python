# generated from process group dmlchartattrs
from __future__ import annotations
from enum import IntEnum

class DmlChartAttrs(IntEnum):

    AxIdX = 0
    AxIdY = 1
    AxIdZ = 2
    DLbls = 3
    DropLines = 4
    IsDropLinesVisible = 5
    HiLowLines = 6
    IsHiLowLinesVisible = 7
    SerLines = 8
    ShowSerLine = 9
    GapDepth = 10
    GapWidth = 11
    Grouping = 12
    Series = 13
    VaryColors = 14
    BarDir = 15
    Shape = 16
    Overlap = 17
    BubbleScale = 18
    ShowNegBubbles = 19
    SizeRepresents = 20
    FirstSliceAng = 21
    HoleSize = 22
    ShowMarker = 23
    Smooth = 24
    UpDownBars = 25
    CustSplit = 26
    OfPieType = 27
    SecondPieSize = 28
    SplitPos = 29
    SplitType = 30
    RadarStyle = 31
    ScatterStyle = 32
    BandFmts = 33
    Wireframe = 34
    Extensions = 35

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
