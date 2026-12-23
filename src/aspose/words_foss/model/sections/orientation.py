# generated from process group orientation
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Orientation(IntEnum):

    PORTRAIT = 1
    Portrait = PORTRAIT
    LANDSCAPE = 2
    Landscape = LANDSCAPE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Orientation.name = _api.names({'LANDSCAPE': 'Landscape', 'PORTRAIT': 'Portrait'})
