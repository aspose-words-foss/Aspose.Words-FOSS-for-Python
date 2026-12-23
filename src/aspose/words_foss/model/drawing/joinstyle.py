# generated from process group joinstyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class JoinStyle(IntEnum):

    BEVEL = 0
    Bevel = BEVEL
    MITER = 1
    Miter = MITER
    ROUND = 2
    Round = ROUND

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


JoinStyle.name = _api.names({'BEVEL': 'Bevel', 'MITER': 'Miter', 'ROUND': 'Round'})
