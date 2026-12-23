# generated from process group tablecontentalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TableContentAlignment(IntEnum):

    AUTO = 0
    Auto = AUTO
    LEFT = 1
    Left = LEFT
    CENTER = 2
    Center = CENTER
    RIGHT = 3
    Right = RIGHT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TableContentAlignment.name = _api.names({'AUTO': 'Auto', 'CENTER': 'Center', 'LEFT': 'Left', 'RIGHT': 'Right'})
