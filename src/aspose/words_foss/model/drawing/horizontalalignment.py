# generated from process group horizontalalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HorizontalAlignment(IntEnum):

    NONE = 0
    None_ = NONE
    DEFAULT = 0
    Default = DEFAULT
    LEFT = 1
    Left = LEFT
    CENTER = 2
    Center = CENTER
    RIGHT = 3
    Right = RIGHT
    INSIDE = 4
    Inside = INSIDE
    OUTSIDE = 5
    Outside = OUTSIDE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HorizontalAlignment.name = _api.names({'CENTER': 'Center', 'DEFAULT': 'Default', 'INSIDE': 'Inside', 'LEFT': 'Left', 'NONE': 'None_', 'OUTSIDE': 'Outside', 'RIGHT': 'Right'})
