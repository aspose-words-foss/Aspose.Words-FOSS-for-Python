# generated from process group cssfontfaceformat
from __future__ import annotations
from enum import IntEnum

class CssFontFaceFormat(IntEnum):

    Unknown = 0
    Collection = 1
    EmbeddedOpentype = 2
    OpenType = 3
    Svg = 4
    TrueType = 5
    Woff = 6
    Woff2 = 7

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
