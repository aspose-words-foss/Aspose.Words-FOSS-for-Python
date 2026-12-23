# generated from process group stylepanesortmethod
from __future__ import annotations
from enum import IntEnum

class StylePaneSortMethod(IntEnum):

    Name = 0
    Priority = 1
    Default = 2
    Font = 3
    BasedOn = 4
    StyleType = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
