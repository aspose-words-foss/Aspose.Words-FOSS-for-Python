# generated from process group dmlfunctionoperator
from __future__ import annotations
from enum import IntEnum

class DmlFunctionOperator(IntEnum):

    Equal = 0
    Greater = 1
    GreaterOrEqual = 2
    Less = 3
    LessOrEqual = 4
    NotEqual = 5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
