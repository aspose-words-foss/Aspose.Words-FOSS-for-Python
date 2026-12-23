# generated from process group chartstyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ChartStyle(IntEnum):

    NORMAL = 0
    Normal = NORMAL
    MUTED = 1
    Muted = MUTED
    SATURATED = 2
    Saturated = SATURATED
    SHADED = 3
    Shaded = SHADED
    FLAT = 4
    Flat = FLAT
    SHADOWED = 5
    Shadowed = SHADOWED
    GRADIENT = 6
    Gradient = GRADIENT
    ORIGINAL = 7
    Original = ORIGINAL
    TRANSPARENT1 = 8
    Transparent1 = TRANSPARENT1
    TRANSPARENT2 = 9
    Transparent2 = TRANSPARENT2
    OUTLINE = 10
    Outline = OUTLINE
    OUTLINE_BLACK = 11
    OutlineBlack = OUTLINE_BLACK
    BLACK = 12
    Black = BLACK
    GREY = 13
    Grey = GREY
    BLUE = 14
    Blue = BLUE
    SHADED_PLOT = 15
    ShadedPlot = SHADED_PLOT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ChartStyle.name = _api.names({'BLACK': 'Black', 'BLUE': 'Blue', 'FLAT': 'Flat', 'GRADIENT': 'Gradient', 'GREY': 'Grey', 'MUTED': 'Muted', 'NORMAL': 'Normal', 'ORIGINAL': 'Original', 'OUTLINE': 'Outline', 'OUTLINE_BLACK': 'OutlineBlack', 'SATURATED': 'Saturated', 'SHADED': 'Shaded', 'SHADED_PLOT': 'ShadedPlot', 'SHADOWED': 'Shadowed', 'TRANSPARENT1': 'Transparent1', 'TRANSPARENT2': 'Transparent2'})
