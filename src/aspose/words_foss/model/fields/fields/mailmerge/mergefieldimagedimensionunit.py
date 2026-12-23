# generated from process group mergefieldimagedimensionunit
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MergeFieldImageDimensionUnit(IntEnum):

    POINT = 0
    Point = POINT
    PERCENT = 1
    Percent = PERCENT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MergeFieldImageDimensionUnit.name = _api.names({'PERCENT': 'Percent', 'POINT': 'Point'})
