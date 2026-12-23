# generated from process group justificationmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class JustificationMode(IntEnum):

    EXPAND = 0
    Expand = EXPAND
    COMPRESS = 1
    Compress = COMPRESS
    COMPRESS_KANA = 2
    CompressKana = COMPRESS_KANA

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


JustificationMode.name = _api.names({'COMPRESS': 'Compress', 'COMPRESS_KANA': 'CompressKana', 'EXPAND': 'Expand'})
