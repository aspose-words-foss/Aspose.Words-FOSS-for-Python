# generated from process group linestyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LineStyle(IntEnum):

    NONE = 0
    None_ = NONE
    SINGLE = 1
    Single = SINGLE
    THICK = 2
    Thick = THICK
    DOUBLE = 3
    Double = DOUBLE
    HAIRLINE = 5
    Hairline = HAIRLINE
    DOT = 6
    Dot = DOT
    DASH_LARGE_GAP = 7
    DashLargeGap = DASH_LARGE_GAP
    DOT_DASH = 8
    DotDash = DOT_DASH
    DOT_DOT_DASH = 9
    DotDotDash = DOT_DOT_DASH
    TRIPLE = 10
    Triple = TRIPLE
    THIN_THICK_SMALL_GAP = 11
    ThinThickSmallGap = THIN_THICK_SMALL_GAP
    THICK_THIN_SMALL_GAP = 12
    ThickThinSmallGap = THICK_THIN_SMALL_GAP
    THIN_THICK_THIN_SMALL_GAP = 13
    ThinThickThinSmallGap = THIN_THICK_THIN_SMALL_GAP
    THIN_THICK_MEDIUM_GAP = 14
    ThinThickMediumGap = THIN_THICK_MEDIUM_GAP
    THICK_THIN_MEDIUM_GAP = 15
    ThickThinMediumGap = THICK_THIN_MEDIUM_GAP
    THIN_THICK_THIN_MEDIUM_GAP = 16
    ThinThickThinMediumGap = THIN_THICK_THIN_MEDIUM_GAP
    THIN_THICK_LARGE_GAP = 17
    ThinThickLargeGap = THIN_THICK_LARGE_GAP
    THICK_THIN_LARGE_GAP = 18
    ThickThinLargeGap = THICK_THIN_LARGE_GAP
    THIN_THICK_THIN_LARGE_GAP = 19
    ThinThickThinLargeGap = THIN_THICK_THIN_LARGE_GAP
    WAVE = 20
    Wave = WAVE
    DOUBLE_WAVE = 21
    DoubleWave = DOUBLE_WAVE
    DASH_SMALL_GAP = 22
    DashSmallGap = DASH_SMALL_GAP
    DASH_DOT_STROKER = 23
    DashDotStroker = DASH_DOT_STROKER
    EMBOSS_3D = 24
    Emboss3D = EMBOSS_3D
    ENGRAVE_3D = 25
    Engrave3D = ENGRAVE_3D
    OUTSET = 26
    Outset = OUTSET
    INSET = 27
    Inset = INSET

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LineStyle.name = _api.names({'DASH_DOT_STROKER': 'DashDotStroker', 'DASH_LARGE_GAP': 'DashLargeGap', 'DASH_SMALL_GAP': 'DashSmallGap', 'DOT': 'Dot', 'DOT_DASH': 'DotDash', 'DOT_DOT_DASH': 'DotDotDash', 'DOUBLE': 'Double', 'DOUBLE_WAVE': 'DoubleWave', 'EMBOSS_3D': 'Emboss3D', 'ENGRAVE_3D': 'Engrave3D', 'HAIRLINE': 'Hairline', 'INSET': 'Inset', 'NONE': 'None_', 'OUTSET': 'Outset', 'SINGLE': 'Single', 'THICK': 'Thick', 'THICK_THIN_LARGE_GAP': 'ThickThinLargeGap', 'THICK_THIN_MEDIUM_GAP': 'ThickThinMediumGap', 'THICK_THIN_SMALL_GAP': 'ThickThinSmallGap', 'THIN_THICK_LARGE_GAP': 'ThinThickLargeGap', 'THIN_THICK_MEDIUM_GAP': 'ThinThickMediumGap', 'THIN_THICK_SMALL_GAP': 'ThinThickSmallGap', 'THIN_THICK_THIN_LARGE_GAP': 'ThinThickThinLargeGap', 'THIN_THICK_THIN_MEDIUM_GAP': 'ThinThickThinMediumGap', 'THIN_THICK_THIN_SMALL_GAP': 'ThinThickThinSmallGap', 'TRIPLE': 'Triple', 'WAVE': 'Wave'})
