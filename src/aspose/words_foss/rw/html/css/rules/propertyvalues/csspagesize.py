# generated from process group csspagesize
from __future__ import annotations
from enum import IntEnum

class CssPageSize(IntEnum):

    NotSpecified = 0
    A5 = 1
    A4 = 2
    A3 = 3
    B5 = 4
    B4 = 5
    Letter = 6
    Legal = 7
    Ledger = 8

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
