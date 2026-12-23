# generated from process group tiffplanarconfigurationcore
from __future__ import annotations
from enum import IntEnum

class TiffPlanarConfigurationCore(IntEnum):

    Chunky = 1
    Planar = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
