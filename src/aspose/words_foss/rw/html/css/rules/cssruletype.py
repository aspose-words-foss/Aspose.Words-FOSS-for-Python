# generated from process group cssruletype
from __future__ import annotations
from enum import IntEnum

class CssRuleType(IntEnum):

    Style = 0
    Import = 1
    Media = 2
    Page = 3
    FontFace = 4
    List = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
