# generated from process group absolutepositiontabalignment
from __future__ import annotations
from enum import IntEnum

class AbsolutePositionTabAlignment(IntEnum):

    Left = 0
    Center = 1
    Right = 2
    Default = 0

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
