# generated from process group shapetextorientation
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ShapeTextOrientation(IntEnum):

    HORIZONTAL = 0
    Horizontal = HORIZONTAL
    DOWNWARD = 1
    Downward = DOWNWARD
    UPWARD = 2
    Upward = UPWARD
    VERTICAL_FAR_EAST = 3
    VerticalFarEast = VERTICAL_FAR_EAST
    VERTICAL_ROTATED_FAR_EAST = 4
    VerticalRotatedFarEast = VERTICAL_ROTATED_FAR_EAST
    WORD_ART_VERTICAL = 5
    WordArtVertical = WORD_ART_VERTICAL
    WORD_ART_VERTICAL_RIGHT_TO_LEFT = 6
    WordArtVerticalRightToLeft = WORD_ART_VERTICAL_RIGHT_TO_LEFT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ShapeTextOrientation.name = _api.names({'DOWNWARD': 'Downward', 'HORIZONTAL': 'Horizontal', 'UPWARD': 'Upward', 'VERTICAL_FAR_EAST': 'VerticalFarEast', 'VERTICAL_ROTATED_FAR_EAST': 'VerticalRotatedFarEast', 'WORD_ART_VERTICAL': 'WordArtVertical', 'WORD_ART_VERTICAL_RIGHT_TO_LEFT': 'WordArtVerticalRightToLeft'})
