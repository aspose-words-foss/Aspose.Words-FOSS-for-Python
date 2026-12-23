# generated from process group emftype
from __future__ import annotations
from enum import IntEnum

class EmfType(IntEnum):

    EmfOnly = 0
    EmfPlusDual = 1
    EmfPlusOnly = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
