# generated from process group webstandard
from __future__ import annotations
from enum import IntEnum

class WebStandard(IntEnum):

    XhtmlTransitionalQuirks = 0
    XhtmlTransitional = 1
    Html5 = 2
    Epub = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
