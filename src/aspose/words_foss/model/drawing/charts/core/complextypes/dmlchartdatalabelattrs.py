# generated from process group dmlchartdatalabelattrs
from __future__ import annotations
from enum import IntEnum

class DmlChartDataLabelAttrs(IntEnum):

    None_ = 0
    Delete = 1
    DLblPos = 2
    Idx = 3
    Layout = 4
    NumFmt = 5
    Separator = 6
    ShowBubbleSize = 7
    ShowCatName = 8
    ShowLegendKey = 9
    ShowPercent = 10
    ShowSerName = 11
    ShowVal = 12
    ShowLeaderLines = 13
    ShowDataLabelsRange = 14
    SpPr = 15
    Tx = 16
    TxPr = 17
    LeaderLines = 18
    Extensions = 19
    XForSave = 20
    ShapePr = 21
    FieldTable = 22

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
