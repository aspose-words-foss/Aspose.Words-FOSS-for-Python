# generated from process group gradientvariant
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class GradientVariant(IntEnum):

    NONE = 0
    None_ = NONE
    VARIANT1 = 1
    Variant1 = VARIANT1
    VARIANT2 = 2
    Variant2 = VARIANT2
    VARIANT3 = 3
    Variant3 = VARIANT3
    VARIANT4 = 4
    Variant4 = VARIANT4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


GradientVariant.name = _api.names({'NONE': 'None_', 'VARIANT1': 'Variant1', 'VARIANT2': 'Variant2', 'VARIANT3': 'Variant3', 'VARIANT4': 'Variant4'})
