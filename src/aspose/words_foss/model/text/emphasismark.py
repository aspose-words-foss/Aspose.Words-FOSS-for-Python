# generated from process group emphasismark
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EmphasisMark(IntEnum):

    NONE = 0
    None_ = NONE
    OVER_SOLID_CIRCLE = 1
    OverSolidCircle = OVER_SOLID_CIRCLE
    OVER_COMMA = 2
    OverComma = OVER_COMMA
    OVER_WHITE_CIRCLE = 3
    OverWhiteCircle = OVER_WHITE_CIRCLE
    UNDER_SOLID_CIRCLE = 4
    UnderSolidCircle = UNDER_SOLID_CIRCLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EmphasisMark.name = _api.names({'NONE': 'None_', 'OVER_COMMA': 'OverComma', 'OVER_SOLID_CIRCLE': 'OverSolidCircle', 'OVER_WHITE_CIRCLE': 'OverWhiteCircle', 'UNDER_SOLID_CIRCLE': 'UnderSolidCircle'})
