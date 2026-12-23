# generated from process group officemathdisplaytype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OfficeMathDisplayType(IntEnum):

    DISPLAY = 0
    Display = DISPLAY
    INLINE = 1
    Inline = INLINE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OfficeMathDisplayType.name = _api.names({'DISPLAY': 'Display', 'INLINE': 'Inline'})
