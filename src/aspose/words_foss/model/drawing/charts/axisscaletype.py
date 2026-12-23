# generated from process group axisscaletype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisScaleType(IntEnum):

    LINEAR = 0
    Linear = LINEAR
    LOGARITHMIC = 1
    Logarithmic = LOGARITHMIC

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisScaleType.name = _api.names({'LINEAR': 'Linear', 'LOGARITHMIC': 'Logarithmic'})
