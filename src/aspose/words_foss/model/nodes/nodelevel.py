# generated from process group nodelevel
from __future__ import annotations
from enum import IntEnum

class NodeLevel(IntEnum):

    Document = 0
    Section = 1
    SectionStory = 2
    Block = 3
    Row = 4
    Cell = 5
    Inline = 6
    Other = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
