# generated from process group axistimeunit
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisTimeUnit(IntEnum):

    AUTOMATIC = 0
    Automatic = AUTOMATIC
    DAYS = 1
    Days = DAYS
    MONTHS = 2
    Months = MONTHS
    YEARS = 3
    Years = YEARS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisTimeUnit.name = _api.names({'AUTOMATIC': 'Automatic', 'DAYS': 'Days', 'MONTHS': 'Months', 'YEARS': 'Years'})
