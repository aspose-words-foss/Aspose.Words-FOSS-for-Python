# generated from process group watermarklayout
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WatermarkLayout(IntEnum):

    HORIZONTAL = 0
    Horizontal = HORIZONTAL
    DIAGONAL = 315
    Diagonal = DIAGONAL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WatermarkLayout.name = _api.names({'DIAGONAL': 'Diagonal', 'HORIZONTAL': 'Horizontal'})
