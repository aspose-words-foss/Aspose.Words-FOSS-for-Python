# generated from process group pageverticalalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PageVerticalAlignment(IntEnum):

    BOTTOM = 3
    Bottom = BOTTOM
    CENTER = 1
    Center = CENTER
    JUSTIFY = 2
    Justify = JUSTIFY
    TOP = 0
    Top = TOP

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PageVerticalAlignment.name = _api.names({'BOTTOM': 'Bottom', 'CENTER': 'Center', 'JUSTIFY': 'Justify', 'TOP': 'Top'})
