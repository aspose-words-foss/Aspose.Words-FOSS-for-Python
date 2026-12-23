# generated from process group dmldiagramtextalignment
from __future__ import annotations
from enum import IntEnum

class DmlDiagramTextAlignment(IntEnum):

    Left = 0
    Center = 1
    Right = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
