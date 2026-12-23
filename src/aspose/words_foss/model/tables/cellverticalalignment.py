# generated from process group cellverticalalignment
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class CellVerticalAlignment(IntEnum):

    TOP = 0
    Top = TOP
    CENTER = 1
    Center = CENTER
    BOTTOM = 2
    Bottom = BOTTOM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


CellVerticalAlignment.name = _api.names({'BOTTOM': 'Bottom', 'CENTER': 'Center', 'TOP': 'Top'})
