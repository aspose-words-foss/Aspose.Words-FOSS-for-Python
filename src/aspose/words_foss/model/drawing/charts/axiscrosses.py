# generated from process group axiscrosses
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisCrosses(IntEnum):

    AUTOMATIC = 0
    Automatic = AUTOMATIC
    MAXIMUM = 1
    Maximum = MAXIMUM
    MINIMUM = 2
    Minimum = MINIMUM
    CUSTOM = 3
    Custom = CUSTOM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisCrosses.name = _api.names({'AUTOMATIC': 'Automatic', 'CUSTOM': 'Custom', 'MAXIMUM': 'Maximum', 'MINIMUM': 'Minimum'})
