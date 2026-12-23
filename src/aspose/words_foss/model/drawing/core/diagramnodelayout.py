# generated from process group diagramnodelayout
from __future__ import annotations
from enum import IntEnum

class DiagramNodeLayout(IntEnum):

    Standard = 0
    BothHanging = 1
    RightHanging = 2
    LeftHanging = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
