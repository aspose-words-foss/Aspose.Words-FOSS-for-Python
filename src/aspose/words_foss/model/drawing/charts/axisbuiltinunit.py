# generated from process group axisbuiltinunit
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class AxisBuiltInUnit(IntEnum):

    NONE = 0
    None_ = NONE
    CUSTOM = 1
    Custom = CUSTOM
    BILLIONS = 2
    Billions = BILLIONS
    HUNDRED_MILLIONS = 3
    HundredMillions = HUNDRED_MILLIONS
    HUNDREDS = 4
    Hundreds = HUNDREDS
    HUNDRED_THOUSANDS = 5
    HundredThousands = HUNDRED_THOUSANDS
    MILLIONS = 6
    Millions = MILLIONS
    TEN_MILLIONS = 7
    TenMillions = TEN_MILLIONS
    TEN_THOUSANDS = 8
    TenThousands = TEN_THOUSANDS
    THOUSANDS = 9
    Thousands = THOUSANDS
    TRILLIONS = 10
    Trillions = TRILLIONS
    PERCENTAGE = 11
    Percentage = PERCENTAGE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


AxisBuiltInUnit.name = _api.names({'BILLIONS': 'Billions', 'CUSTOM': 'Custom', 'HUNDRED_MILLIONS': 'HundredMillions', 'HUNDRED_THOUSANDS': 'HundredThousands', 'HUNDREDS': 'Hundreds', 'MILLIONS': 'Millions', 'NONE': 'None_', 'PERCENTAGE': 'Percentage', 'TEN_MILLIONS': 'TenMillions', 'TEN_THOUSANDS': 'TenThousands', 'THOUSANDS': 'Thousands', 'TRILLIONS': 'Trillions'})
