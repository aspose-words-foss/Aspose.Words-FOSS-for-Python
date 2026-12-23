# generated from process group tableader
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TabLeader(IntEnum):

    NONE = 0
    None_ = NONE
    DOTS = 1
    Dots = DOTS
    DASHES = 2
    Dashes = DASHES
    LINE = 3
    Line = LINE
    HEAVY = 4
    Heavy = HEAVY
    MIDDLE_DOT = 5
    MiddleDot = MIDDLE_DOT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TabLeader.name = _api.names({'DASHES': 'Dashes', 'DOTS': 'Dots', 'HEAVY': 'Heavy', 'LINE': 'Line', 'MIDDLE_DOT': 'MiddleDot', 'NONE': 'None_'})
