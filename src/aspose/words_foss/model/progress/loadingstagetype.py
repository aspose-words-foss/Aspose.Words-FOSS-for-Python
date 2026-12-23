# generated from process group loadingstagetype
from __future__ import annotations
from enum import IntEnum

class LoadingStageType(IntEnum):

    Reading = 1024
    Processing = 262144

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
