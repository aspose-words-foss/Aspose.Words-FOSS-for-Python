# generated from process group ziperroraction
from __future__ import annotations
from enum import IntEnum

class ZipErrorAction(IntEnum):

    Throw = 0
    Skip = 1
    Retry = 2
    InvokeErrorEvent = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
