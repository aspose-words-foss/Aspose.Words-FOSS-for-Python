# generated from process group markersymbol
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkerSymbol(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    CIRCLE = 1
    Circle = CIRCLE
    DASH = 2
    Dash = DASH
    DIAMOND = 3
    Diamond = DIAMOND
    DOT = 4
    Dot = DOT
    NONE = 5
    None_ = NONE
    PICTURE = 6
    Picture = PICTURE
    PLUS = 7
    Plus = PLUS
    SQUARE = 8
    Square = SQUARE
    STAR = 9
    Star = STAR
    TRIANGLE = 10
    Triangle = TRIANGLE
    X = 11

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkerSymbol.name = _api.names({'CIRCLE': 'Circle', 'DASH': 'Dash', 'DEFAULT': 'Default', 'DIAMOND': 'Diamond', 'DOT': 'Dot', 'NONE': 'None_', 'PICTURE': 'Picture', 'PLUS': 'Plus', 'SQUARE': 'Square', 'STAR': 'Star', 'TRIANGLE': 'Triangle'})
