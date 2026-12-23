# generated from process group dmloutlinepropertiesids
from __future__ import annotations
from enum import IntEnum

class DmlOutlinePropertiesIds(IntEnum):

    WidthInEmus = 0
    LineMiterLimit = 1
    CompoundLineType = 2
    LineEndingCapType = 3
    StrokeAlignment = 4
    Dash = 5
    LineJoinStyle = 6
    HeadLineEndStyle = 7
    TailLineEndStyle = 8
    Fill = 9
    Extensions = 10

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
