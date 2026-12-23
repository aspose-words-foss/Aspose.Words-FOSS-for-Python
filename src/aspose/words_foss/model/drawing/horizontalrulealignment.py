# generated from process group horizontalrulealignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HorizontalRuleAlignment(IntEnum):

    LEFT = 0
    Left = LEFT
    CENTER = 1
    Center = CENTER
    RIGHT = 2
    Right = RIGHT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HorizontalRuleAlignment.name = _api.names({'CENTER': 'Center', 'LEFT': 'Left', 'RIGHT': 'Right'})
