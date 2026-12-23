# generated from process group csslistruletype
from __future__ import annotations
from enum import IntEnum

class CssListRuleType(IntEnum):

    ListDef = 0
    ListLevel = 1
    ListLfo = 2
    ListLevelLfo = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
