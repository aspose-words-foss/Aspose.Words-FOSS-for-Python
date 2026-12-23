# generated from process group oleembeddingtype
from __future__ import annotations
from enum import IntEnum

class OleEmbeddingType(IntEnum):

    Ole1Package = 0
    Ole1NativeStream = 1
    Ole2Storage = 2
    Ole2StreamContents = 3
    Ole2StreamPackage = 4
    Ole2StreamEmbeddedOdf = 5
    Ole2StreamEquationNative = 6

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
