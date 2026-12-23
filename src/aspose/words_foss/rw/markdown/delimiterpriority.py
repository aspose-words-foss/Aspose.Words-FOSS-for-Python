# generated from process group delimiterpriority
from __future__ import annotations
from enum import IntEnum

class DelimiterPriority(IntEnum):

    Lowest = -2147483648
    Emphases = -2147483647
    LinkText = -2147483646
    LinkDestination = -2147483645
    AutoLink = -2147483644
    InlineCode = -2147483644
    Highest = 2147483647

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
