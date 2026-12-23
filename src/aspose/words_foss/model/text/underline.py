# generated from process group underline
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class Underline(IntEnum):

    NONE = 0
    None_ = NONE
    SINGLE = 1
    Single = SINGLE
    WORDS = 2
    Words = WORDS
    DOUBLE = 3
    Double = DOUBLE
    DOTTED = 4
    Dotted = DOTTED
    THICK = 6
    Thick = THICK
    DASH = 7
    Dash = DASH
    DASH_LONG = 39
    DashLong = DASH_LONG
    DOT_DASH = 9
    DotDash = DOT_DASH
    DOT_DOT_DASH = 10
    DotDotDash = DOT_DOT_DASH
    WAVY = 11
    Wavy = WAVY
    DOTTED_HEAVY = 20
    DottedHeavy = DOTTED_HEAVY
    DASH_HEAVY = 23
    DashHeavy = DASH_HEAVY
    DASH_LONG_HEAVY = 55
    DashLongHeavy = DASH_LONG_HEAVY
    DOT_DASH_HEAVY = 25
    DotDashHeavy = DOT_DASH_HEAVY
    DOT_DOT_DASH_HEAVY = 26
    DotDotDashHeavy = DOT_DOT_DASH_HEAVY
    WAVY_HEAVY = 27
    WavyHeavy = WAVY_HEAVY
    WAVY_DOUBLE = 43
    WavyDouble = WAVY_DOUBLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


Underline.name = _api.names({'DASH': 'Dash', 'DASH_HEAVY': 'DashHeavy', 'DASH_LONG': 'DashLong', 'DASH_LONG_HEAVY': 'DashLongHeavy', 'DOT_DASH': 'DotDash', 'DOT_DASH_HEAVY': 'DotDashHeavy', 'DOT_DOT_DASH': 'DotDotDash', 'DOT_DOT_DASH_HEAVY': 'DotDotDashHeavy', 'DOTTED': 'Dotted', 'DOTTED_HEAVY': 'DottedHeavy', 'DOUBLE': 'Double', 'NONE': 'None_', 'SINGLE': 'Single', 'THICK': 'Thick', 'WAVY': 'Wavy', 'WAVY_DOUBLE': 'WavyDouble', 'WAVY_HEAVY': 'WavyHeavy', 'WORDS': 'Words'})
