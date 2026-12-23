# generated from process group cssstylesheettype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class CssStyleSheetType(IntEnum):

    INLINE = 0
    Inline = INLINE
    EMBEDDED = 1
    Embedded = EMBEDDED
    EXTERNAL = 2
    External = EXTERNAL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


CssStyleSheetType.name = _api.names({'EMBEDDED': 'Embedded', 'EXTERNAL': 'External', 'INLINE': 'Inline'})
