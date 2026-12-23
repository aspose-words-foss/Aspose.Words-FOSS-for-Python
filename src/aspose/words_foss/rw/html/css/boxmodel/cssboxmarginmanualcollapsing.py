# generated from process group cssboxmarginmanualcollapsing
from __future__ import annotations
from enum import IntEnum

class CssBoxMarginManualCollapsing(IntEnum):

    Separate = 0
    Collapse = 1
    Zero = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
