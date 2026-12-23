# generated from process group dashstyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DashStyle(IntEnum):

    SOLID = 0
    Solid = SOLID
    SHORT_DASH = 1
    ShortDash = SHORT_DASH
    SHORT_DOT = 2
    ShortDot = SHORT_DOT
    SHORT_DASH_DOT = 3
    ShortDashDot = SHORT_DASH_DOT
    SHORT_DASH_DOT_DOT = 4
    ShortDashDotDot = SHORT_DASH_DOT_DOT
    DOT = 5
    Dot = DOT
    DASH = 6
    Dash = DASH
    LONG_DASH = 7
    LongDash = LONG_DASH
    DASH_DOT = 8
    DashDot = DASH_DOT
    LONG_DASH_DOT = 9
    LongDashDot = LONG_DASH_DOT
    LONG_DASH_DOT_DOT = 10
    LongDashDotDot = LONG_DASH_DOT_DOT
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


DashStyle.name = _api.names({'DASH': 'Dash', 'DASH_DOT': 'DashDot', 'DEFAULT': 'Default', 'DOT': 'Dot', 'LONG_DASH': 'LongDash', 'LONG_DASH_DOT': 'LongDashDot', 'LONG_DASH_DOT_DOT': 'LongDashDotDot', 'SHORT_DASH': 'ShortDash', 'SHORT_DASH_DOT': 'ShortDashDot', 'SHORT_DASH_DOT_DOT': 'ShortDashDotDot', 'SHORT_DOT': 'ShortDot', 'SOLID': 'Solid'})
