# generated from process group compressionstrategy
from __future__ import annotations
from enum import IntEnum

class CompressionStrategy(IntEnum):

    Default = 0
    Filtered = 1
    HuffmanOnly = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
