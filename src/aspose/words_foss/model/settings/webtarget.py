# generated from process group webtarget
from __future__ import annotations
from enum import IntEnum

class WebTarget(IntEnum):

    None_ = 0
    XhtmlPlusCss1 = 1
    Html4PlusCss1 = 2
    XhtmlPlusCss2 = 3
    Html4PlusCss2 = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
