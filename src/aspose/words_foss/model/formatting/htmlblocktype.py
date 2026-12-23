# generated from process group htmlblocktype
from __future__ import annotations
from enum import IntEnum

class HtmlBlockType(IntEnum):

    Div = 0
    BlockQuote = 1
    Body = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
