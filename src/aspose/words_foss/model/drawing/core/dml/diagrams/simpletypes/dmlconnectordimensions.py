# generated from process group dmlconnectordimensions
from __future__ import annotations
from enum import IntEnum

class DmlConnectorDimensions(IntEnum):

    OneDimensional = 0
    TwoDimensional = 1
    Custom = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
