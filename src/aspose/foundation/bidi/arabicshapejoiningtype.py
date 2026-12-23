# generated from process group arabicshapejoiningtype
from __future__ import annotations
from enum import IntEnum

class ArabicShapeJoiningType(IntEnum):

    R = 0
    L = 1
    D = 2
    C = 3
    U = 4
    T = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
