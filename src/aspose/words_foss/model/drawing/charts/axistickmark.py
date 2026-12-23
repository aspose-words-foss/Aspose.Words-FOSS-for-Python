# generated from process group axistickmark
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisTickMark(IntEnum):

    CROSS = 0
    Cross = CROSS
    INSIDE = 1
    Inside = INSIDE
    OUTSIDE = 2
    Outside = OUTSIDE
    NONE = 3
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisTickMark.name = _api.names({'CROSS': 'Cross', 'INSIDE': 'Inside', 'NONE': 'None_', 'OUTSIDE': 'Outside'})
