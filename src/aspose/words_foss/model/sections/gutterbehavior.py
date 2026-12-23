# generated from process group gutterbehavior
from __future__ import annotations
from enum import IntEnum

class GutterBehavior(IntEnum):

    Normal = 0
    Column = 1
    HeaderFooter = 2
    FloatingShapePositioning = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
