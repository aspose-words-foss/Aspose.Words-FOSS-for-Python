# generated from process group bordertype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BorderType(IntEnum):

    NONE = -1
    None_ = NONE
    BOTTOM = 0
    Bottom = BOTTOM
    LEFT = 1
    Left = LEFT
    RIGHT = 2
    Right = RIGHT
    TOP = 3
    Top = TOP
    HORIZONTAL = 4
    Horizontal = HORIZONTAL
    VERTICAL = 5
    Vertical = VERTICAL
    DIAGONAL_DOWN = 6
    DiagonalDown = DIAGONAL_DOWN
    DIAGONAL_UP = 7
    DiagonalUp = DIAGONAL_UP

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


BorderType.name = _api.names({'BOTTOM': 'Bottom', 'DIAGONAL_DOWN': 'DiagonalDown', 'DIAGONAL_UP': 'DiagonalUp', 'HORIZONTAL': 'Horizontal', 'LEFT': 'Left', 'NONE': 'None_', 'RIGHT': 'Right', 'TOP': 'Top', 'VERTICAL': 'Vertical'})
