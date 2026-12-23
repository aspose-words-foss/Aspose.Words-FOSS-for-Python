# generated from process group embeddedfontformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EmbeddedFontFormat(IntEnum):

    EMBEDDED_OPEN_TYPE = 0
    EmbeddedOpenType = EMBEDDED_OPEN_TYPE
    OPEN_TYPE = 1
    OpenType = OPEN_TYPE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EmbeddedFontFormat.name = _api.names({'EMBEDDED_OPEN_TYPE': 'EmbeddedOpenType', 'OPEN_TYPE': 'OpenType'})
