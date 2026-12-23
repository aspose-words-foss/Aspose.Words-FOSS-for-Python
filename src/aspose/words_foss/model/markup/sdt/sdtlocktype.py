# generated from process group sdtlocktype
from __future__ import annotations
from enum import IntEnum

class SdtLockType(IntEnum):

    Unlocked = 0
    ContentLocked = 1
    SdtAndContentLocked = 2
    SdtLocked = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
