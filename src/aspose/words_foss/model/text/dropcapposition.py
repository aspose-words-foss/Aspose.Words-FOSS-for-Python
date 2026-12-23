# generated from process group dropcapposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DropCapPosition(IntEnum):

    NONE = 0
    None_ = NONE
    NORMAL = 1
    Normal = NORMAL
    MARGIN = 2
    Margin = MARGIN

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


DropCapPosition.name = _api.names({'MARGIN': 'Margin', 'NONE': 'None_', 'NORMAL': 'Normal'})
