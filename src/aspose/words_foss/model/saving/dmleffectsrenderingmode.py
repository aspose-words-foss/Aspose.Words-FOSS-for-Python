# generated from process group dmleffectsrenderingmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DmlEffectsRenderingMode(IntEnum):

    SIMPLIFIED = 0
    Simplified = SIMPLIFIED
    NONE = 1
    None_ = NONE
    FINE = 2
    Fine = FINE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


DmlEffectsRenderingMode.name = _api.names({'FINE': 'Fine', 'NONE': 'None_', 'SIMPLIFIED': 'Simplified'})
