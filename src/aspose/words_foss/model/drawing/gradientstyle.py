# generated from process group gradientstyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class GradientStyle(IntEnum):

    NONE = -1
    None_ = NONE
    HORIZONTAL = 1
    Horizontal = HORIZONTAL
    VERTICAL = 2
    Vertical = VERTICAL
    DIAGONAL_UP = 3
    DiagonalUp = DIAGONAL_UP
    DIAGONAL_DOWN = 4
    DiagonalDown = DIAGONAL_DOWN
    FROM_CORNER = 5
    FromCorner = FROM_CORNER
    FROM_CENTER = 6
    FromCenter = FROM_CENTER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


GradientStyle.name = _api.names({'DIAGONAL_DOWN': 'DiagonalDown', 'DIAGONAL_UP': 'DiagonalUp', 'FROM_CENTER': 'FromCenter', 'FROM_CORNER': 'FromCorner', 'HORIZONTAL': 'Horizontal', 'NONE': 'None_', 'VERTICAL': 'Vertical'})
