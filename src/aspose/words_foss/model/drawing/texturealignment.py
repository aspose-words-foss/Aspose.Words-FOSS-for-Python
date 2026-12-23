# generated from process group texturealignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextureAlignment(IntEnum):

    TOP_LEFT = 0
    TopLeft = TOP_LEFT
    TOP = 1
    Top = TOP
    TOP_RIGHT = 2
    TopRight = TOP_RIGHT
    LEFT = 3
    Left = LEFT
    CENTER = 4
    Center = CENTER
    RIGHT = 5
    Right = RIGHT
    BOTTOM_LEFT = 6
    BottomLeft = BOTTOM_LEFT
    BOTTOM = 7
    Bottom = BOTTOM
    BOTTOM_RIGHT = 8
    BottomRight = BOTTOM_RIGHT
    NONE = 9
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextureAlignment.name = _api.names({'BOTTOM': 'Bottom', 'BOTTOM_LEFT': 'BottomLeft', 'BOTTOM_RIGHT': 'BottomRight', 'CENTER': 'Center', 'LEFT': 'Left', 'NONE': 'None_', 'RIGHT': 'Right', 'TOP': 'Top', 'TOP_LEFT': 'TopLeft', 'TOP_RIGHT': 'TopRight'})
