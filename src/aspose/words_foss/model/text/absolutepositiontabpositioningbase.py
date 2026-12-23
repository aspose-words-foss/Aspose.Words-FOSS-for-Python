# generated from process group absolutepositiontabpositioningbase
from __future__ import annotations
from enum import IntEnum

class AbsolutePositionTabPositioningBase(IntEnum):

    Indent = 0
    Margin = 1
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
