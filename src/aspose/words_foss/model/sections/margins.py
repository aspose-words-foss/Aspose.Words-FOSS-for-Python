# generated from process group margins
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Margins(IntEnum):

    NORMAL = 0
    Normal = NORMAL
    NARROW = 1
    Narrow = NARROW
    MODERATE = 2
    Moderate = MODERATE
    WIDE = 3
    Wide = WIDE
    MIRRORED = 4
    Mirrored = MIRRORED
    CUSTOM = 5
    Custom = CUSTOM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Margins.name = _api.names({'CUSTOM': 'Custom', 'MIRRORED': 'Mirrored', 'MODERATE': 'Moderate', 'NARROW': 'Narrow', 'NORMAL': 'Normal', 'WIDE': 'Wide'})
