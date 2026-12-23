# generated from process group imagebinarizationmethodcore
from __future__ import annotations
from enum import IntEnum

class ImageBinarizationMethodCore(IntEnum):

    Threshold = 0
    FloydSteinbergDithering = 1

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
