# generated from process group axisgroup
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisGroup(IntEnum):

    PRIMARY = 0
    Primary = PRIMARY
    SECONDARY = 1
    Secondary = SECONDARY

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisGroup.name = _api.names({'PRIMARY': 'Primary', 'SECONDARY': 'Secondary'})
