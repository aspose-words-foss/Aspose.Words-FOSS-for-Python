# generated from process group imlrenderingmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImlRenderingMode(IntEnum):

    FALLBACK = 0
    Fallback = FALLBACK
    INK_ML = 1
    InkML = INK_ML

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImlRenderingMode.name = _api.names({'FALLBACK': 'Fallback', 'INK_ML': 'InkML'})
