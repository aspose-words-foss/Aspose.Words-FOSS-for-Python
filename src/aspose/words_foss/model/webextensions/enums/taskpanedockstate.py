# generated from process group taskpanedockstate
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TaskPaneDockState(IntEnum):

    RIGHT = 0
    Right = RIGHT
    LEFT = 1
    Left = LEFT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TaskPaneDockState.name = _api.names({'LEFT': 'Left', 'RIGHT': 'Right'})
