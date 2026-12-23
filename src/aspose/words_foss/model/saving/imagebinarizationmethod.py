# generated from process group imagebinarizationmethod
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ImageBinarizationMethod(IntEnum):

    THRESHOLD = 0
    Threshold = THRESHOLD
    FLOYD_STEINBERG_DITHERING = 1
    FloydSteinbergDithering = FLOYD_STEINBERG_DITHERING

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ImageBinarizationMethod.name = _api.names({'FLOYD_STEINBERG_DITHERING': 'FloydSteinbergDithering', 'THRESHOLD': 'Threshold'})
