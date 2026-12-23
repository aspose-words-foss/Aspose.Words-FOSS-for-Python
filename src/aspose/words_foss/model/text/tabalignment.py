# generated from process group tabalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TabAlignment(IntEnum):

    LEFT = 0
    Left = LEFT
    CENTER = 1
    Center = CENTER
    RIGHT = 2
    Right = RIGHT
    DECIMAL = 3
    Decimal = DECIMAL
    BAR = 4
    Bar = BAR
    LIST = 6
    List = LIST
    CLEAR = 7
    Clear = CLEAR

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TabAlignment.name = _api.names({'BAR': 'Bar', 'CENTER': 'Center', 'CLEAR': 'Clear', 'DECIMAL': 'Decimal', 'LEFT': 'Left', 'LIST': 'List', 'RIGHT': 'Right'})
