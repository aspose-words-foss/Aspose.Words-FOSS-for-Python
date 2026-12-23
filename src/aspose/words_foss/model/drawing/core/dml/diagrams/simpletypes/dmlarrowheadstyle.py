# generated from process group dmlarrowheadstyle
from __future__ import annotations
from enum import IntEnum

class DmlArrowheadStyle(IntEnum):

    ArrowheadPresent = 0
    Auto = 1
    NoArrowhead = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
