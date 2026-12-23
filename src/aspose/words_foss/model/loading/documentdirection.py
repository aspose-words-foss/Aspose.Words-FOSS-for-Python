# generated from process group documentdirection
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DocumentDirection(IntEnum):

    LEFT_TO_RIGHT = 0
    LeftToRight = LEFT_TO_RIGHT
    RIGHT_TO_LEFT = 1
    RightToLeft = RIGHT_TO_LEFT
    AUTO = 2
    Auto = AUTO

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


DocumentDirection.name = _api.names({'AUTO': 'Auto', 'LEFT_TO_RIGHT': 'LeftToRight', 'RIGHT_TO_LEFT': 'RightToLeft'})
