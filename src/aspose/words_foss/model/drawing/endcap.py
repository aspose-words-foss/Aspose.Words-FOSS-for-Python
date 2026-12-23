# generated from process group endcap
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EndCap(IntEnum):

    ROUND = 0
    Round = ROUND
    SQUARE = 1
    Square = SQUARE
    FLAT = 2
    Flat = FLAT
    DEFAULT = 2
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EndCap.name = _api.names({'DEFAULT': 'Default', 'FLAT': 'Flat', 'ROUND': 'Round', 'SQUARE': 'Square'})
