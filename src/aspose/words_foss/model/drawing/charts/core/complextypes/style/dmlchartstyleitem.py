# generated from process group dmlchartstyleitem
from __future__ import annotations
from enum import IntEnum

class DmlChartStyleItem(IntEnum):

    AxisTitle = 0
    CategoryAxis = 1
    ChartArea = 2
    DataLabel = 3
    DataLabelCallout = 4
    DataPoint = 5
    DataPoint3D = 6
    DataPointLine = 7
    DataPointMarker = 8
    DataPointWireframe = 9
    DataTable = 10
    DownBar = 11
    DropLine = 12
    ErrorBar = 13
    Floor = 14
    GridlineMajor = 15
    GridlineMinor = 16
    HighLowLine = 17
    LeaderLine = 18
    Legend = 19
    PlotArea = 20
    PlotArea3D = 21
    SeriesAxis = 22
    SeriesLine = 23
    Title = 24
    TrendLine = 25
    TrendlineLabel = 26
    UpBar = 27
    ValueAxis = 28
    Wall = 29

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
