# generated from process group dmlnodetype
from __future__ import annotations
from enum import IntEnum

class DmlNodeType(IntEnum):

    Shape = 0
    ConnectorShape = 1
    Picture = 2
    GroupShape = 3
    SpTree = 4
    LockedCanvas = 5
    Chart = 6
    Diagram = 7
    WordprocessingShape = 8
    WordprocessingGroupShape = 9
    WordprocessingCanvas = 10
    ContentPart = 11
    GraphicFrame = 12
    ChartEx = 13

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
