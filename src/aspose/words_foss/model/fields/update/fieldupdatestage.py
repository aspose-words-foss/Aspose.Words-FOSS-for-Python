# generated from process group fieldupdatestage
from __future__ import annotations
from enum import IntEnum

class FieldUpdateStage(IntEnum):

    MainLoop = 0
    DeferredUpdateRef = 1
    DeferredUpdateLayout = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
