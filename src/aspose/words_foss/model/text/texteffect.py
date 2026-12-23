# generated from process group texteffect
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextEffect(IntEnum):

    NONE = 0
    None_ = NONE
    LAS_VEGAS_LIGHTS = 1
    LasVegasLights = LAS_VEGAS_LIGHTS
    BLINKING_BACKGROUND = 2
    BlinkingBackground = BLINKING_BACKGROUND
    SPARKLE_TEXT = 3
    SparkleText = SPARKLE_TEXT
    MARCHING_BLACK_ANTS = 4
    MarchingBlackAnts = MARCHING_BLACK_ANTS
    MARCHING_RED_ANTS = 5
    MarchingRedAnts = MARCHING_RED_ANTS
    SHIMMER = 6
    Shimmer = SHIMMER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextEffect.name = _api.names({'BLINKING_BACKGROUND': 'BlinkingBackground', 'LAS_VEGAS_LIGHTS': 'LasVegasLights', 'MARCHING_BLACK_ANTS': 'MarchingBlackAnts', 'MARCHING_RED_ANTS': 'MarchingRedAnts', 'NONE': 'None_', 'SHIMMER': 'Shimmer', 'SPARKLE_TEXT': 'SparkleText'})
