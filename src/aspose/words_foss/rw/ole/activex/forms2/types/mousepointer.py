# generated from process group mousepointer
from __future__ import annotations
from enum import IntEnum

class MousePointer(IntEnum):

    Default = 0
    Arrow = 1
    Cross = 2
    IBeam = 3
    SizeNESW = 6
    SizeNS = 7
    SizeNWSE = 8
    SizeWE = 9
    UpArrow = 10
    HourGlass = 11
    NoDrop = 12
    AppStarting = 13
    Help = 14
    SizeAll = 15
    Custom = 99

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
