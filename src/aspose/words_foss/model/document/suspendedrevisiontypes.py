# generated from process group suspendedrevisiontypes
from __future__ import annotations
from enum import IntEnum

class SuspendedRevisionTypes(IntEnum):

    All = 0
    Move = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
