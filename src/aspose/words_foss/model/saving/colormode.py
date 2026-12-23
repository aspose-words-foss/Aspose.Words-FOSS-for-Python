# generated from process group colormode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ColorMode(IntEnum):

    NORMAL = 0
    Normal = NORMAL
    GRAYSCALE = 1
    Grayscale = GRAYSCALE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ColorMode.name = _api.names({'GRAYSCALE': 'Grayscale', 'NORMAL': 'Normal'})
