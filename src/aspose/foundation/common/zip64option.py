# generated from process group zip64option
from __future__ import annotations
from enum import IntEnum

class Zip64Option(IntEnum):

    Default = 0
    Never = 0
    AsNecessary = 1
    Always = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
