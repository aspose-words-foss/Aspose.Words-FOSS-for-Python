# generated from process group fielddisplayrangetype
from __future__ import annotations
from enum import IntEnum

class FieldDisplayRangeType(IntEnum):

    FieldResult = 0
    WholeField = 1
    FakeResult = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
