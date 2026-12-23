# generated from process group dmlnvholder
from __future__ import annotations
from enum import IntEnum

class DmlNvHolder(IntEnum):

    ConnectionShape = 0
    GraphicFrame = 1
    GroupShape = 2
    Picture = 3
    Shape = 4
    ContentPart = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
