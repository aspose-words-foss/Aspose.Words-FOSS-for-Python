# generated from process group dmlcharttype
from __future__ import annotations
from enum import IntEnum

class DmlChartType(IntEnum):

    AreaChart = 0
    Area3DChart = 1
    LineChart = 2
    Line3DChart = 3
    StockChart = 4
    RadarChart = 5
    ScatterChart = 6
    PieChart = 7
    Pie3DChart = 8
    DoughnutChart = 9
    BarChart = 10
    Bar3DChart = 11
    OfPieChart = 12
    SurfaceChart = 13
    Surface3DChart = 14
    BubbleChart = 15
    ChartExChart = 16

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
