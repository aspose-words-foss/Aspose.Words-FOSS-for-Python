# generated from process group dmldiagramhorizontalalignment
from __future__ import annotations
from enum import IntEnum

class DmlDiagramHorizontalAlignment(IntEnum):

    Center = 0
    Left = 1
    None_ = 2
    Right = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
