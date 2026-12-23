# generated from process group footnotelocation
from __future__ import annotations
from enum import IntEnum

class FootnoteLocation(IntEnum):

    BottomOfPage = 1
    BeneathText = 2
    EndOfSection = 0
    EndOfDocument = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
