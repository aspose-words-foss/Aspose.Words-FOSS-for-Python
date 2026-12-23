# generated from process group textorientation
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextOrientation(IntEnum):

    HORIZONTAL = 0
    Horizontal = HORIZONTAL
    DOWNWARD = 1
    Downward = DOWNWARD
    UPWARD = 3
    Upward = UPWARD
    HORIZONTAL_ROTATED_FAR_EAST = 4
    HorizontalRotatedFarEast = HORIZONTAL_ROTATED_FAR_EAST
    VERTICAL_FAR_EAST = 5
    VerticalFarEast = VERTICAL_FAR_EAST
    VERTICAL_ROTATED_FAR_EAST = 7
    VerticalRotatedFarEast = VERTICAL_ROTATED_FAR_EAST

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextOrientation.name = _api.names({'DOWNWARD': 'Downward', 'HORIZONTAL': 'Horizontal', 'HORIZONTAL_ROTATED_FAR_EAST': 'HorizontalRotatedFarEast', 'UPWARD': 'Upward', 'VERTICAL_FAR_EAST': 'VerticalFarEast', 'VERTICAL_ROTATED_FAR_EAST': 'VerticalRotatedFarEast'})
