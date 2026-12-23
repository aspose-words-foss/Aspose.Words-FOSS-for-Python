# generated from process group dmllock
from __future__ import annotations
from enum import IntEnum

class DmlLock(IntEnum):

    NoGroup = 0
    NoSelect = 1
    NoRotation = 2
    NoChangeAspect = 3
    NoMove = 4
    NoResize = 5
    NoEditPoints = 6
    NoAdjustHandles = 7
    NoChangeArrowheads = 8
    NoChangeShapeType = 9
    NoDrilldown = 10
    NoUngroup = 11
    NoCrop = 12
    NoTextEdit = 13

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
