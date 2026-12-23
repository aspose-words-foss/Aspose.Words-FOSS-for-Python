# generated from process group wrapside
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WrapSide(IntEnum):

    BOTH = 0
    Both = BOTH
    LEFT = 1
    Left = LEFT
    RIGHT = 2
    Right = RIGHT
    LARGEST = 3
    Largest = LARGEST
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WrapSide.name = _api.names({'BOTH': 'Both', 'DEFAULT': 'Default', 'LARGEST': 'Largest', 'LEFT': 'Left', 'RIGHT': 'Right'})
