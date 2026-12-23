# generated from process group direntrytype
from __future__ import annotations
from enum import IntEnum

class DirEntryType(IntEnum):

    Invalid = 0
    Storage = 1
    Stream = 2
    LockBytes = 3
    Property = 4
    Root = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
