# generated from process group axisticklabelposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisTickLabelPosition(IntEnum):

    HIGH = 0
    High = HIGH
    LOW = 1
    Low = LOW
    NEXT_TO_AXIS = 2
    NextToAxis = NEXT_TO_AXIS
    NONE = 3
    None_ = NONE
    DEFAULT = 2
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisTickLabelPosition.name = _api.names({'DEFAULT': 'Default', 'HIGH': 'High', 'LOW': 'Low', 'NEXT_TO_AXIS': 'NextToAxis', 'NONE': 'None_'})
