# generated from process group crossbetween
from __future__ import annotations
from enum import IntEnum

class CrossBetween(IntEnum):

    Between = 0
    MidpointOfCategory = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
