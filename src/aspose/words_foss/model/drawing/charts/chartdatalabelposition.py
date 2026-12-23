# generated from process group chartdatalabelposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartDataLabelPosition(IntEnum):

    CENTER = 0
    Center = CENTER
    LEFT = 1
    Left = LEFT
    RIGHT = 2
    Right = RIGHT
    ABOVE = 3
    Above = ABOVE
    BELOW = 4
    Below = BELOW
    INSIDE_BASE = 5
    InsideBase = INSIDE_BASE
    INSIDE_END = 6
    InsideEnd = INSIDE_END
    OUTSIDE_END = 7
    OutsideEnd = OUTSIDE_END
    BEST_FIT = 8
    BestFit = BEST_FIT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartDataLabelPosition.name = _api.names({'ABOVE': 'Above', 'BELOW': 'Below', 'BEST_FIT': 'BestFit', 'CENTER': 'Center', 'INSIDE_BASE': 'InsideBase', 'INSIDE_END': 'InsideEnd', 'LEFT': 'Left', 'OUTSIDE_END': 'OutsideEnd', 'RIGHT': 'Right'})
