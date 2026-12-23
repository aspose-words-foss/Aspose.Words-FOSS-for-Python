# generated from process group legendposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LegendPosition(IntEnum):

    NONE = 0
    None_ = NONE
    BOTTOM = 1
    Bottom = BOTTOM
    LEFT = 2
    Left = LEFT
    RIGHT = 3
    Right = RIGHT
    TOP = 4
    Top = TOP
    TOP_RIGHT = 5
    TopRight = TOP_RIGHT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LegendPosition.name = _api.names({'BOTTOM': 'Bottom', 'LEFT': 'Left', 'NONE': 'None_', 'RIGHT': 'Right', 'TOP': 'Top', 'TOP_RIGHT': 'TopRight'})
