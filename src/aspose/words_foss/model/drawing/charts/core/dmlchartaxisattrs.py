# generated from process group dmlchartaxisattrs
from __future__ import annotations
from enum import IntEnum

class DmlChartAxisAttrs(IntEnum):

    AxId = 0
    IsAutoCategoryType = 1
    IsDateCategoryAxis = 2
    AxPos = 3
    BaseTimeUnit = 4
    Crosses = 5
    CrossesAt = 6
    CrossAx = 7
    CrossBetween = 8
    DisplayUnit = 9
    LblAlgn = 10
    TickLabelOffset = 11
    MajorUnit = 12
    MajorUnitScale = 13
    MinorUnit = 14
    MinorUnitScale = 15
    MajorTickMark = 16
    MinorTickMark = 17
    MajorGridlines = 18
    MinorGridlines = 19
    NoMultiLvlLbl = 20
    NumFmt = 21
    Scaling = 22
    SpPr = 23
    TickLblPos = 24
    TickLabelSpacing = 25
    TickLabelSpacingIsAuto = 26
    TickLblExtensions = 27
    TickMarkSpacing = 28
    MajorTickMarkExtensions = 29
    MinorTickMarkExtensions = 30
    TxPr = 31
    Hidden = 32

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
