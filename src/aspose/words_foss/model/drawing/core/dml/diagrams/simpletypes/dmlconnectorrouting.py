# generated from process group dmlconnectorrouting
from __future__ import annotations
from enum import IntEnum

class DmlConnectorRouting(IntEnum):

    Bending = 0
    Curve = 1
    LongCurve = 2
    Straight = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
